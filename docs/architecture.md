# Architecture and failure model

`manifest → four required gates → decision engine → evidence report`. Missing, failed, or unknown gates fail closed. Dependency evidence covers lock/compatibility checks; security evidence covers approved scanning; permission evidence covers least privilege; failure-path evidence covers timeout, retry, rollback, and replay exercises. Rollback has an accountable owner and trigger. Replay requires stable idempotency keys and a dead-letter destination.
