git rev-parse HEAD
git status --porcelain
git grep -n client-only HEAD -- apps/web/src apps/web/package.json
docker build --progress=plain --target build -t astro-trace-build:27e20ea apps/web
docker run --rm astro-trace-build:27e20ea npm explain client-only
docker build --progress=plain -t astro-trace-release:27e20ea apps/web
docker image inspect --format '{{.Id}} {{json .RepoDigests}}' astro-trace-release:27e20ea
$e='docs/compliance/evidence/client-only-27e20ea'
$t=Join-Path $env:TEMP ('astro-trace-output-'+[guid]::NewGuid())
$c=docker create astro-trace-build:27e20ea
docker cp "${c}:/web/.next" $t
docker rm $c
python -B "$e/trace.py" $t
rg -l --glob '*client-reference-manifest.js' client-only "$t/server"
Get-Content "$e/runtime.cjs" -Raw | docker run --rm -i astro-trace-release:27e20ea node
# Supplementary clean build in private copy
$t=Join-Path $env:TEMP ('astro-web-trace-'+[guid]::NewGuid())
Copy-Item apps/web $t -Recurse
Set-Location $t
npm ci
npm explain client-only
$env:NEXT_TELEMETRY_DISABLED='1'
npm run build
