# 部署

## Docker

```bash
docker build -t memoria .
docker run -p 8000:8000 memoria
```

## docker-compose

```bash
docker compose up -d
```

## Kubernetes

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

## Helm

```bash
helm install memoria helm/memoria
```

## GitHub Actions

- `ci.yml`：多版本 Python 测试 + compileall + pytest
- `docker-publish.yml`：打 tag 时发布镜像到 ghcr.io
- `codeql.yml`：每周 CodeQL 安全扫描
