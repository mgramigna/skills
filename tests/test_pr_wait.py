import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from unittest.mock import patch


script = Path(__file__).resolve().parents[1] / 'skills/babysit-pr/scripts/pr-wait'
loader = SourceFileLoader('pr_wait', str(script))
watcher = module_from_spec(spec_from_loader(loader.name, loader))
loader.exec_module(watcher)


def comment(n):
    return dict(id=str(n), url=f'link-{n}', author=None, viewerDidAuthor=False, state='SUBMITTED')


def check(status, job=123, attempt=1):
    return dict(id=str(job), databaseId=job, name='test', detailsUrl='link',
                status='IN_PROGRESS' if status == 'PENDING' else 'COMPLETED', conclusion=status,
                checkSuite={'workflowRun': {'databaseId': 42, 'runAttempt': attempt}})


def snapshot(status='PENDING', **overrides):
    pr = dict(state='OPEN', head='abc', mergeable='MERGEABLE', comments=[], reviews=[],
              reviewThreads=[], contexts=[check(status)])
    return {**pr, **overrides}


class WatchTest(unittest.TestCase):
    def setUp(self):
        state = tempfile.TemporaryDirectory()
        self.addCleanup(state.cleanup)
        env = patch.dict(os.environ, XDG_STATE_HOME=state.name)
        env.start()
        self.addCleanup(env.stop)
        self.now = 1_000_000

    def run_watch(self, snapshots, *options):
        def sleep(seconds):
            self.now += seconds

        out, err = io.StringIO(), io.StringIO()
        args = ['pr-wait', 'https://github.com/example/repo/pull/1', *options]
        with patch('sys.argv', args), patch.object(watcher, 'snapshot', side_effect=snapshots), \
                patch.object(watcher.time, 'sleep', sleep), patch.object(watcher.time, 'time', lambda: self.now), \
                patch.object(watcher.time, 'monotonic', lambda: self.now), redirect_stdout(out), redirect_stderr(err):
            watcher.main()
        self.assertEqual(err.getvalue(), '')
        self.assertEqual(len(out.getvalue().splitlines()), 1)
        return json.loads(out.getvalue())

    def test_hours_of_polls_and_transient_error_emit_only_one_result(self):
        events = [snapshot()] * 240 + [RuntimeError('HTTP 502'), snapshot('SUCCESS'),
                                         snapshot(), snapshot('SUCCESS'), snapshot('SUCCESS')]
        self.assertEqual(self.run_watch(events), {'head': 'abc', 'checks_passed': 1})
        self.assertEqual(self.now, 1_000_000 + 244 * 60)

    def test_review_and_ci_arrive_together_then_reply_during_fix_survives_push(self):
        thread = dict(isResolved=False, comments={'nodes': [comment(3)]})
        pr = snapshot('FAILURE', comments=[comment(1)], reviews=[dict(comment(2), body='fix')],
                      reviewThreads=[thread])
        event = self.run_watch([pr])
        self.assertEqual(event['feedback']['items'], ['link-1', 'link-2', 'link-3'])
        self.assertEqual(event['failed']['items'][0]['run'], 42)
        thread['comments']['nodes'].append(comment(4))
        updated = dict(pr, head='def', contexts=[check('PENDING')])
        self.assertEqual(self.run_watch([updated])['stopped'], 'head_changed')
        self.assertEqual(self.run_watch([updated], '--head', 'def')['feedback']['items'], ['link-4'])
        self.assertTrue(self.run_watch([updated], '--once')['waiting'])

    def test_ignore_noise_and_drain_feedback_without_loss(self):
        bot = dict(comment(90), author={'__typename': 'Bot', 'login': 'vercel'})
        pr = snapshot(comments=[bot, dict(comment(91), viewerDidAuthor=True)] + [comment(i) for i in range(12)],
                      reviews=[dict(comment(92), body='', state='APPROVED')],
                      reviewThreads=[dict(isResolved=True, comments={'nodes': [comment(93)]})])
        self.assertEqual(self.run_watch([pr])['feedback']['count'], 12)
        self.assertEqual(self.run_watch([pr], '--once')['feedback']['items'], ['link-10', 'link-11'])

    def test_rerun_hides_only_the_old_job(self):
        old = snapshot('FAILURE')
        rerun = snapshot(contexts=[check('FAILURE', job=456, attempt=2)])
        event = self.run_watch([old, old, rerun], '--retried', '123')
        self.assertEqual(event['failed']['items'][0]['attempt'], 2)
        event = self.run_watch([old] * 6)
        self.assertTrue(event['failed']['items'][0]['retryRequested'])

    def test_approval_gate_wakes_instead_of_waiting_forever(self):
        gated = snapshot(contexts=[dict(check('PENDING'), status='WAITING')])
        self.assertEqual(self.run_watch([gated])['failed']['items'][0]['status'], 'WAITING')

    def test_empty_checks_never_count_as_success(self):
        self.assertEqual(self.run_watch([snapshot(contexts=[])] * 16)['stopped'], 'no_checks')

    def test_timeout_and_follow(self):
        self.assertEqual(self.run_watch([snapshot()], '--timeout', '15'), {'waiting': True})
        events = [snapshot('SUCCESS'), snapshot('SUCCESS'), snapshot(state='MERGED')]
        self.assertEqual(self.run_watch(events, '--follow')['stopped'], 'merged')

    def test_paginate_only_incomplete_connections(self):
        def page(items, after=None):
            return dict(nodes=items, pageInfo=dict(hasNextPage=bool(after), endCursor=after))

        pr = dict(state='OPEN', headRefOid='abc', mergeable='MERGEABLE')
        first = dict(pr, comments=page([], 'cursor'), reviewThreads=page([]), reviews=page([]),
                     statusCheckRollup=dict(commit={'oid': 'abc'}, contexts=page([check('SUCCESS')])))
        second = dict(pr, comments=page([comment(1)]))
        with patch.object(watcher, 'fetch', side_effect=[first, second]) as fetch:
            self.assertEqual(watcher.snapshot('example/repo', '1')['comments'], [comment(1)])
            self.assertEqual(fetch.call_args.args[-1], {'comments': 'cursor'})
