#!/usr/bin/env pwsh

# Test script to verify JSON output format
$obj = [PSCustomObject]@{
    BRANCH_NAME = "001-test-branch"
    SPEC_FILE = "test/spec.md"
    FEATURE_NUM = "001"
    HAS_GIT = $true
}

$jsonOutput = $obj | ConvertTo-Json -Compress
Write-Output $jsonOutput

# Verify it can be parsed back
try {
    $parsed = $jsonOutput | ConvertFrom-Json
    Write-Output "SUCCESS: JSON is valid and can be parsed"
    Write-Output "Parsed object type: $($parsed.GetType().Name)"
} catch {
    Write-Output "ERROR: Failed to parse JSON - $($_.Exception.Message)"
}