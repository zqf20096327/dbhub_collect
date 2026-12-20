<p align="center"><img src="assets/banner.svg" alt="job-queue-mini" width="100%"></p>

[![CI](https://github.com/oyedelemartins480-lab/job-queue-mini/actions/workflows/ci.yml/badge.svg)](https://github.com/oyedelemartins480-lab/job-queue-mini/actions/workflows/ci.yml) ![Python 3.10+](https://img.shields.io/badge/Python%203.10%2B-60a5fa?style=flat&labelColor=0e131b) ![zero dependencies](https://img.shields.io/badge/zero%20dependencies-60a5fa?style=flat&labelColor=0e131b) ![no Redis](https://img.shields.io/badge/no%20Redis-60a5fa?style=flat&labelColor=0e131b) [![MIT](https://img.shields.io/badge/licence-MIT-8b98a9?style=flat)](LICENSE)

Someone signs up and your server sends an email before answering. The mail service is slow today, so signing up is slow today. Or it's down, and the email is gone for good.

The fix is to write the job down, answer straight away, and let another process do it. Usually that means Redis and Celery. For a small app, one SQLite file will do.

```console
$ python -m examples.tasks
queued job 1
queued job 2
queued job 3

$ jobqueue work examples.tasks --until-empty
job 1 send_receipt, attempt 1/5: done
job 2 send_receipt, attempt 1/5: retry
job 3 send_receipt, attempt 1/5: dead
job 2 send_receipt, attempt 2/5: done

$ jobqueue status examples.tasks
queued 0  running 0  done 2  dead 1
dead #3 send_receipt {"email": "nobody"}  nobody is not an email address
```

Tobi's email failed, waited and worked. The broken address was set aside with its reason, not retried for ever.

## Use it

```bash
pip install git+https://github.com/oyedelemartins480-lab/job-queue-mini
```

```python
# tasks.py
from jobqueue import Queue, GiveUp

queue = Queue("jobs.db")

@queue.task
def send_receipt(order_id):
    ...

# in your web app
send_receipt.later(order_id=42)

# with options
queue.add("send_receipt", {"order_id": 42}, delay=3600, max_attempts=3, unique_key="receipt-42")
```

```bash
jobqueue work tasks        # run as many of these as you like
```

| You want | Do this |
| --- | --- |
| Run it in an hour | `delay=3600` |
| Never queue it twice | `unique_key="receipt-42"` |
| Stop retrying, it's hopeless | `raise GiveUp("no such user")` in the task |
| See what failed | `jobqueue status tasks` |
| Try a dead job again | `jobqueue revive tasks 3` |

## Three problems a queue has to solve

**Two workers grab the same job.** Picking a job and marking it taken happen in a single `UPDATE … RETURNING`, so there's no gap between them. A test runs 8 workers over 100 jobs and checks each ran once.

**A worker dies halfway.** A worker doesn't own a job, it *leases* it for 60 seconds and keeps renewing. If it dies, the renewals stop, the lease runs out and another worker takes over. If the first one was only frozen and wakes up, its late result is ignored.

**Everything fails at once.** When a service goes down, a thousand jobs fail together. Waiting 2, 4, 8, 16 seconds gives it room to recover, and a random factor spreads them out so they don't all return in the same instant.

## Write tasks that can run twice

This queue promises **at least once**, not exactly once. A worker can finish the work and die before saying so, and then the job runs again. No queue can fully avoid that, so make the task safe to repeat: check whether the receipt was sent, or pass an idempotency key to the payment provider.

## When to move on

SQLite allows one writer at a time, so this suits one machine and up to some hundreds of jobs a second. When you need several servers, the same ideas work on Postgres with `FOR UPDATE SKIP LOCKED`, or use Celery or RQ.

## Licence

MIT. See [LICENSE](LICENSE).

---

Built by [Martins Oyedele](https://wmars.live) in Lagos, Nigeria.
