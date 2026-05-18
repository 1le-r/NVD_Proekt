@echo off
echo.
echo  MKTickets - Starting...
echo.

:: Start Python backend
echo  Starting Python API server on port 3000...
start "MKTickets API" cmd /k "cd backend && python server.py"

:: Wait a moment
timeout /t 2 /nobreak >nul

:: Install frontend deps if needed
if not exist "frontend\node_modules" (
    echo  Installing frontend dependencies...
    cd frontend && npm install && cd ..
)

:: Start Vue frontend
echo  Starting Vue frontend on port 5173...
start "MKTickets Frontend" cmd /k "cd frontend && npm run dev"

:: Open browser
timeout /t 3 /nobreak >nul
echo  Opening browser...
start http://localhost:5173

echo.
echo  MKTickets is running!
echo   Frontend: http://localhost:5173
echo   API:      http://localhost:3000
echo.
pause
