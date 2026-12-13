# Verificación del espejo bidireccional GitHub <-> GitLab

Este archivo se creó con un **commit realizado directamente en GitLab**
(vía API, proyecto BENDER_5000/paginas-amarillas-lydl-espana), sin tocar GitHub.

- Si este archivo **aparece también en GitHub**, el espejo
  GitLab -> GitHub funciona (job `mirror-a-github` de `.gitlab-ci.yml`
  y, como refuerzo ante la cuota de minutos de GitLab CI, el job
  programado `.github/workflows/espejo-gitlab-a-github-programado.yml`,
  cada 15 minutos).
- El sentido contrario (GitHub -> GitLab) se verifica con el workflow
  `Mirror GitHub -> GitLab` de GitHub Actions.

Proyecto: Páginas Amarillas de los Lidl de España.

## Resultado de la verificación (13-12-2026)

- **Pendiente al crear este archivo**; se actualiza en el siguiente
  commit una vez confirmado en ambos lados.
