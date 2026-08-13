<#
Build llama.cpp on Windows using CMake (Developer PowerShell for VS recommended)
Run these commands from the 'Developer PowerShell for VS' that provides the MSVC toolchain.

Edit paths as needed. This script is a recipe; run the commands manually in the Developer shell.
#>

Write-Output "Steps to build llama.cpp on Windows (Developer PowerShell):"
Write-Output "1) git clone https://github.com/ggerganov/llama.cpp.git"
Write-Output "2) mkdir build; cd build"
Write-Output "3) cmake .. -A x64"
Write-Output "4) cmake --build . --config Release"
Write-Output "After build, copy the produced main.exe to your project, e.g. copy build\Release\main.exe ..\\llama.cpp\\main.exe"
