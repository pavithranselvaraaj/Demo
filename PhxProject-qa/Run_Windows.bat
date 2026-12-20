@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "PYTHON=.venv\Scripts\python.exe"

echo [1/3] Checking the local Python environment...
if exist "%PYTHON%" goto packages
where py >nul 2>&1
if errorlevel 1 goto usepython
py -3 -m venv .venv
if errorlevel 1 goto usepython
goto packages

:usepython
python -m venv .venv
if errorlevel 1 goto setupfailed

:packages
"%PYTHON%" -c "import sys; sys.exit(sys.version_info < (3, 10))"
if errorlevel 1 goto setupfailed
echo [2/3] Installing or checking the packages in requirements.txt...
"%PYTHON%" -m pip install --disable-pip-version-check -r requirements.txt
if errorlevel 1 goto setupfailed

echo [3/3] Running the SauceDemo POM tests...
"%PYTHON%" -m pytest %*
set "RESULT=%ERRORLEVEL%"
echo.
if "%RESULT%"=="0" echo All selected tests passed.
if not "%RESULT%"=="0" echo See the test output above for details.
if exist "reports\report.html" echo Open reports\report.html in this folder to see the results.
goto done

:setupfailed
echo Setup stopped before the tests ran.
echo Check Python 3.10 or newer, pip, and your internet connection.
echo Check that Python is available by running py -3 --version.
set "RESULT=1"

:done
popd
if "%~1"=="" pause
exit /b %RESULT%
