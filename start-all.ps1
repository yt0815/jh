$root = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Building backend..."
mvn -f "$root\pom.xml" clean package
if ($LASTEXITCODE -ne 0) {
  Write-Host "Backend build failed."
  exit $LASTEXITCODE
}

Write-Host "Installing frontend dependencies..."
npm --prefix "$root\frontend" install
if ($LASTEXITCODE -ne 0) {
  Write-Host "Frontend install failed."
  exit $LASTEXITCODE
}

Write-Host "Starting backend on 18080..."
Start-Process -FilePath java -ArgumentList "-jar", "$root\target\club-manage-system-1.0.0.jar", "--server.port=18080" -WorkingDirectory $root

Write-Host "Starting frontend on 5173..."
Start-Process -FilePath npm.cmd -ArgumentList "run", "dev", "--", "--host", "0.0.0.0" -WorkingDirectory "$root\frontend"

Write-Host ""
Write-Host "Frontend: http://localhost:5173"
Write-Host "Backend:  http://localhost:18080"
