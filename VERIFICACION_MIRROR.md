# Verificación del espejo bidireccional GitHub <-> GitLab

Este archivo se creó con un **commit realizado directamente en GitLab**
(vía API, proyecto BENDER_5000/paginas-amarillas-lydl-espana), sin tocar GitHub.

- Si este archivo **aparece también en GitHub**, el espejo
  GitLab -> GitHub funciona (job `mirror-a-github` de `.gitlab-ci.yml`
  y, como refuerzo ante la cuota de minutos de GitLab CI, el job
  programado `.github/workflows/espejo-gitlab-a-github-programado.yml`,
  cada 15 minutos).
- El sentido contrario (GitHub -> GitLab) se verificó con el workflow
  `Mirror GitHub -> GitLab` de GitHub Actions.

Proyecto: Páginas Amarillas de los Lidl de España.

## Resultado de la verificación (13-12-2026)

- **GitHub → GitLab: ✅ FUNCIONA.** El workflow `Mirror GitHub -> GitLab`
  reflejó `main` y la etiqueta `v1.0.0` en GitLab, comprobado con
  `git ls-remote` (mismo SHA en ambos lados).
- **GitLab → GitHub: ✅ FUNCIONA.** El commit de este archivo, creado
  directamente en GitLab, se reflejó en GitHub con el job
  `Espejo GitLab -> GitHub (programado)` (ejecución manual de prueba
  del job programado cada 15 minutos; run en verde y SHA idéntico
  en ambos lados).
- **CI de pruebas: ✅** el workflow `Probar (Java + .NET)` de GitHub
  Actions pasó en verde en `main` y en `v1.0.0`.
- **Tokens del espejo:** secreto `GITLAB_MIRROR_TOKEN` en GitHub
  (token de proyecto de GitLab, scopes `api` + `write_repository`,
  creado para este espejo, válido hasta el 2027-12-13) y variable
  `GITHUB_TOKEN` en GitLab CI.
- Empujar referencias no crea commits nuevos, así que ambos sentidos
  terminan sin bucles: el segundo en llegar encuentra los mismos SHA.
- **Nota sobre GitLab CI:** los pipelines de GitLab muestran
  `ci_quota_exceeded` (cuota de minutos de CI de la cuenta agotada):
  no es un fallo del código. El job `mirror-a-github` de
  `.gitlab-ci.yml` está definido y funcionará cuando haya minutos;
  mientras tanto el espejo GitLab → GitHub queda cubierto por el job
  programado de GitHub Actions y, en local, por
  `scripts/mirror_sync.sh`.
