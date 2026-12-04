```robotframework
*** Settings ***
Library    SeleniumLibrary
Suite Setup    Open Browser    about:blank    chrome
Suite Teardown    Close Browser

*** Variables ***
${URL}    https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
${USERNAME}    Admin
${PASSWORD}    admin123

*** Test Cases ***
tc_loginthe
    [Documentation]    Login with valid credentials and verify successful login
    Open Browser    ${URL}    chrome
    Input Text    id=username    ${USERNAME}
    Input Text    id=password    ${PASSWORD}
    Click Button    xpath=//input[@type='submit']
    Wait Until Element Is Visible    id=menu
    Verify Element Is Not Visible    id=username
```

**How to use:**  
- Copy the entire script into a file with a `.robot` extension (e.g., `login_test.robot`).  
- Ensure you have Robot Framework and SeleniumLibrary installed (`pip install robotframework seleniumlibrary`).  
- Run with `robot login_test.robot` from the command line, or open the file in an IDE like VS Code with the Robot Framework extension.  

**Explanation:**  
- The test opens the browser, enters the given credentials, clicks the login button, then waits for the main menu element (`id=menu`) to appear, confirming a successful login.  
- It also verifies that the username field is no longer visible (login form closed).  
- The script is self-contained and ready to run without modifications.