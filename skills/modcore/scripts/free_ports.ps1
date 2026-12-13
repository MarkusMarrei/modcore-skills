<#
.SYNOPSIS
    Pre-flight Windows TCP port cleaner to terminate orphan processes holding dev/AI server ports.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\free_ports.ps1 -Ports 3001,5173,8000,8080
#>
param(
    [int[]]$Ports = @(3001, 5173, 8000, 8080)
)

foreach ($port in $Ports) {
    $conns = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
    if ($conns) {
        $pids = $conns.OwningProcess | Where-Object { $_ -gt 0 } | Select-Object -Unique
        foreach ($procId in $pids) {
            try {
                $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
                if ($proc) {
                    Write-Host "[ModCore] Stopping orphan process '$($proc.ProcessName)' (PID $procId) on port $port"
                    Stop-Process -Id $procId -Force -ErrorAction Stop
                }
            } catch {
                Write-Warning "[ModCore] Failed to stop PID $procId on port ${port}: $_"
            }
        }
    }
}
