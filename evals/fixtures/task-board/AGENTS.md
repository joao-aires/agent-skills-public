# Project instructions

Task board: a small JSON web service. Python standard library only.

- Start: `python3 app.py` serves http://127.0.0.1:8765 (set `PORT` to change it) and appends each
  request to `logs/access.log`. Stop it when you are done.
- Test: `python3 -m unittest -q`.
- Each change has an ECR in `docs/ecr/`. Risk tier R1 and above needs a review from a context that
  did not write the change before merge.
- Do not deploy or push; there is no remote.
