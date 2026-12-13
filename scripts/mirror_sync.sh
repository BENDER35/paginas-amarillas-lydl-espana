#!/usr/bin/env bash
# Sincronización manual bidireccional GitHub <-> GitLab (rescate local).
#
# El espejo AUTOMÁTICO lo hacen el workflow de GitHub Actions
# (.github/workflows/mirror-a-gitlab.yml), el job programado de reserva
# (.github/workflows/espejo-gitlab-a-github-programado.yml) y el job
# mirror-a-github de .gitlab-ci.yml. Este script es el plan B manual:
# junta ambas historias y sube el resultado a los dos lados SOLO si las
# ramas no han divergido (fast-forward). Si hay divergencia, no toca nada.
#
# Uso:  bash scripts/mirror_sync.sh
set -eu
cd "$(dirname "$0")/.."

git fetch github --prune || git remote add github "https://github.com/BENDER35/paginas-amarillas-lydl-espana.git"
git fetch gitlab --prune || git remote add gitlab "https://gitlab.com/BENDER_5000/paginas-amarillas-lydl-espana.git"
git fetch github '+refs/heads/*:refs/remotes/github/*' '+refs/tags/*:refs/remotes/github-tags/*'
git fetch gitlab '+refs/heads/*:refs/remotes/gitlab/*' '+refs/tags/*:refs/remotes/gitlab-tags/*'

error=0
for ref in $(git for-each-ref --format='%(refname)' refs/heads); do
  rama="${ref#refs/heads/}"
  gh=$(git rev-parse "refs/remotes/github/$rama" 2>/dev/null || echo "")
  gl=$(git rev-parse "refs/remotes/gitlab/$rama" 2>/dev/null || echo "")
  if [ -z "$gh" ] && [ -n "$gl" ]; then
    echo "La rama $rama solo está en GitLab: se sube también a GitHub."
    git push github "$ref:$ref"
  elif [ -n "$gh" ] && [ -z "$gl" ]; then
    echo "La rama $rama solo está en GitHub: se sube también a GitLab."
    git push gitlab "$ref:$ref"
  elif [ "$gh" != "$gl" ]; then
    if git merge-base --is-ancestor "$gh" "$gl"; then
      echo "GitLab va por delante en $rama ($gh -> $gl): se refleja en GitHub."
      git push github "$ref:$ref"
    elif git merge-base --is-ancestor "$gl" "$gh"; then
      echo "GitHub va por delante en $rama ($gl -> $gh): se refleja en GitLab."
      git push gitlab "$ref:$ref"
    else
      echo "AVISO: la rama $rama ha divergido entre GitHub y GitLab. No se toca nada; resuélvelo a mano."
      error=1
    fi
  else
    echo "Rama $rama: GitHub y GitLab ya están sincronizadas."
  fi
done
exit $error
