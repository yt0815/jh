param(
    [string]$BaseUrl = "http://127.0.0.1:18080"
)

$ErrorActionPreference = "Stop"

function Invoke-Api {
    param(
        [string]$Method,
        [string]$Path,
        [object]$Body = $null,
        [string]$Token = $null
    )

    $headers = @{}
    if ($Token) {
        $headers["Authorization"] = "Bearer $Token"
    }

    $uri = "$BaseUrl$Path"
    if ($null -ne $Body) {
        $jsonBody = $Body | ConvertTo-Json -Depth 8
        return Invoke-RestMethod -Method $Method -Uri $uri -Headers $headers -ContentType "application/json" -Body $jsonBody
    }

    return Invoke-RestMethod -Method $Method -Uri $uri -Headers $headers
}

Write-Host "1) Login as admin..."
$adminLogin = Invoke-Api -Method "POST" -Path "/api/auth/login" -Body @{ username = "admin"; password = "admin123" }
$adminToken = $adminLogin.data.token

Write-Host "2) Load clubs..."
$clubsResp = Invoke-Api -Method "GET" -Path "/api/clubs" -Token $adminToken
if (-not $clubsResp.data -or $clubsResp.data.Count -eq 0) {
    throw "No clubs found. Please login as president and create one club first."
}
$clubId = $clubsResp.data[0].id

$suffix = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
$newUsername = "demo$suffix"
$newStudentNo = "S$suffix"
$newEmail = "demo$suffix@example.com"

Write-Host "3) Register a new demo member: $newUsername ..."
Invoke-Api -Method "POST" -Path "/api/auth/register" -Body @{
    username = $newUsername
    password = "123456"
    realName = "DemoUser$suffix"
    studentNo = $newStudentNo
    email = $newEmail
} | Out-Null

$memberLogin = Invoke-Api -Method "POST" -Path "/api/auth/login" -Body @{ username = $newUsername; password = "123456" }
$memberToken = $memberLogin.data.token

Write-Host "4) Submit join request..."
Invoke-Api -Method "POST" -Path "/api/clubs/$clubId/join-requests" -Token $memberToken -Body @{
    reason = "I want to join this club."
} | Out-Null

Write-Host "5) Login as president and approve join request..."
$presLogin = Invoke-Api -Method "POST" -Path "/api/auth/login" -Body @{ username = "president1"; password = "123456" }
$presToken = $presLogin.data.token

$pendingResp = Invoke-Api -Method "GET" -Path "/api/clubs/$clubId/join-requests/pending" -Token $presToken
$targetRequest = $pendingResp.data | Where-Object { $_.username -eq $newUsername } | Select-Object -First 1
if (-not $targetRequest) {
    throw "Pending join request for $newUsername not found."
}

Invoke-Api -Method "POST" -Path "/api/clubs/$clubId/join-requests/$($targetRequest.requestId)/audit" -Token $presToken -Body @{
    approved = $true
} | Out-Null

Write-Host "6) Create activity..."
$startTime = (Get-Date).AddDays(1).ToString("yyyy-MM-ddTHH:mm:ss")
$endTime = (Get-Date).AddDays(1).AddHours(2).ToString("yyyy-MM-ddTHH:mm:ss")
$activityTitle = "Demo Activity $suffix"

$activityResp = Invoke-Api -Method "POST" -Path "/api/activities" -Token $presToken -Body @{
    clubId = $clubId
    title = $activityTitle
    description = "Demo workflow activity."
    location = "Room 101"
    startTime = $startTime
    endTime = $endTime
    maxParticipants = 100
}

$activityId = $activityResp.data.activityId

Write-Host "7) New member signs up for activity..."
Invoke-Api -Method "POST" -Path "/api/activities/$activityId/signup" -Token $memberToken | Out-Null

Write-Host "8) Load upcoming activities..."
$upcomingResp = Invoke-Api -Method "GET" -Path "/api/activities/upcoming" -Token $memberToken
$matched = $upcomingResp.data | Where-Object { $_.id -eq $activityId } | Select-Object -First 1
if (-not $matched) {
    throw "Created activity $activityId not found in upcoming list."
}

$summary = [PSCustomObject]@{
    BaseUrl = $BaseUrl
    ClubId = $clubId
    DemoUser = $newUsername
    ApprovedRequestId = $targetRequest.requestId
    ActivityId = $activityId
    UpcomingCount = $upcomingResp.data.Count
    Result = "PASS"
}

Write-Host ""
Write-Host "Demo flow completed."
$summary | ConvertTo-Json -Depth 5
