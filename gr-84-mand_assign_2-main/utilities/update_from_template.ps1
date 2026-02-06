$UPSTREAM_URL = "https://git.ntnu.no/TDT4114/mand_assign_2.git"

Set-Location ..
git remote -v

# Try to add upstream remote, if it fails (already exists), update the URL instead
git remote add upstream $UPSTREAM_URL 2>$null
if ($LASTEXITCODE -ne 0) {
    git remote set-url upstream $UPSTREAM_URL
}

git fetch upstream
git merge upstream/main --no-commit -X theirs --allow-unrelated-histories
