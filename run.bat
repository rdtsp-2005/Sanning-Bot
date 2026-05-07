@echo off
title Screen Question Bot
:: Suppress gRPC internal warnings before Python/DLLs load
set GRPC_VERBOSITY=ERROR
set GRPC_TRACE=
echo Starting Screen Question Bot...
echo.
python main.py
if errorlevel 1 (
    echo.
    echo Bot exited with an error. Check the output above.
    pause
)
