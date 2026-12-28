---
name: deploy-and-infrastructure
roles: devops-security
use-when: Docker, Kubernetes, Terraform, releases or production checks
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Containers and deterministic builds
- Use multi-stage builds with pinned base tags (never `:latest`) and copy dependency manifests before source for layer caching.
- Exclude `.git`, `.env`, `.env.*`, `node_modules`, and test artifacts in `.dockerignore`.
- Run containers as a non-root UID (such as `1001`) with `read_only: true`, `cap_drop: [ALL]`, `no-new-privileges:true`, and `tmpfs` for `/tmp`.
- Inject secrets at runtime via env vars or secret mounts, never in image layers or committed `.env` files.
- In Compose, use `depends_on` with `condition: service_healthy`, bind local ports to `127.0.0.1`, and never claim Linux containers validate macOS or Windows.
## Kubernetes workloads
- Set `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, and `capabilities.drop: [ALL]` on pods.
- Use a dedicated `ServiceAccount` with `automountServiceAccountToken: false` unless the workload calls the Kubernetes API.
- Pair `startupProbe` (such as `failureThreshold: 30`, `periodSeconds: 5` = 150s) with `livenessProbe` (`/health`) and `readinessProbe` (`/ready`) instead of `initialDelaySeconds`.
- Set both `requests` and `limits` on every container; HPA scales on `requests` utilization, and missing `requests` default to `limits`.
- Keep `minReplicas: 2` or higher in production, add a `PodDisruptionBudget` without `minAvailable: 0`, and use `maxUnavailable: 0` for rolling updates.
- Set `restartPolicy: OnFailure` or `Never` on Jobs (never `Always`) to avoid infinite restart loops.
- Triage failures with `kubectl describe pod`, `kubectl logs --previous`, and `kubectl get events`.
## Terraform and state
- Split state by environment and blast radius; use an encrypted remote backend with locking (`use_lockfile = true` on S3 for Terraform >= 1.10) and never pass `-lock=false`.
- Pin Terraform and provider versions, commit `.terraform.lock.hcl`, and keep `.terraform/`, `*.tfstate`, and secret-bearing `terraform.tfvars` out of git.
- Prefer `for_each` over `count` for named resources so removing an item does not shift indexes and recreate later resources.
- Protect stateful resources with `prevent_destroy = true`, and use `moved`, `import`, or `removed` (`destroy = false`) blocks instead of editing state by hand.
- Keep secrets out of `.tf` files and `terraform output -json` logs; mark sensitive outputs `sensitive = true` and remember state still stores them.
- Run `terraform fmt -recursive`, `terraform validate`, and `terraform plan -out=tfplan`, inspect `-/+` and `-` lines, and apply only the reviewed `tfplan`.
## Releases and post-deploy checks
- Use rolling updates for backward-compatible changes, blue-green for instant rollback (at 2x capacity), or canary (such as 5% then 50% traffic) for risky releases.
- Audit local git diff, CI, startup env validation, reversible migrations, webhook signatures/idempotency, and a tested rollback (`kubectl rollout undo` or previous tagged image).
- Never treat green CI alone as production readiness; block release if auth, webhook idempotency, safe migrations, or rollback paths are missing.
- After deploy, check HTTP 200, API health latency, static assets (2xx/3xx), and SSE heartbeats.
- Alert immediately on 5xx responses, >5 new console errors, or LCP > 4s; flag CLS > 0.1 or >2x baseline response time.
## Check before done
- Base images, providers, and lockfiles are pinned, and no secrets exist in images, code, or unencrypted state.
- Containers and pods run non-root with dropped capabilities, read-only root filesystems, health probes, and resource requests/limits.
- Terraform changes were applied from a reviewed `tfplan` with no unexpected destroys or replacements.
- Rollback commands, backward-compatible migrations, and post-deploy HTTP, asset, and health checks are verified.
