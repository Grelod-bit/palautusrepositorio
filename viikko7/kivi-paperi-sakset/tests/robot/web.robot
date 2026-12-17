*** Settings ***
Library    Browser
Library    web_app_library.py
Suite Setup    Launch App
Suite Teardown    Stop Web App
Test Setup    Open App Page
Test Teardown    Close Browser

*** Test Cases ***
Landing Page Offers All Game Modes
    Page Text Should Be    css=h1    Kivi, paperi, sakset
    Page Text Should Be    css=[data-testid="mode-pvp"] strong    Pelaa kahdestaan
    Page Text Should Be    css=[data-testid="mode-basic"] strong    Pelaa perus-tekoälyä vastaan
    Page Text Should Be    css=[data-testid="mode-improved"] strong    Pelaa parannettua tekoälyä vastaan
    ${page}=    Get Text    body
    Should Not Contain    ${page}    Pieni peli, suuret klassikot
    Should Not Contain    ${page}    Valitse viisaasti.
    Should Not Contain    ${page}    SUOMALAINEN KLASSIKKO

Player-vs-player Game Supports Both Turns And Score Outcomes
    Click    css=[data-testid="mode-pvp"]
    Page Text Should Be    css=[data-testid="turn-prompt"]    Pelaaja 1 valitsee siirron
    Click    css=[data-testid="move-p"]
    Page Text Should Be    css=[data-testid="turn-prompt"]    Pelaaja 2 valitsee siirron
    Click    css=[data-testid="move-k"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-one"]    1
    Page Text Should Be    css=[data-testid="score-player-two"]    0
    Page Text Should Be    css=[data-testid="draw-count"]    0
    Click    css=[data-testid="move-s"]
    Click    css=[data-testid="move-s"]
    Click    css=[data-testid="move-k"]
    Click    css=[data-testid="move-p"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-two"]    1
    Page Text Should Be    css=[data-testid="score-player-one"]    1
    Page Text Should Be    css=[data-testid="draw-count"]    1

Player-vs-player Game Ends When A Player Wins Five Rounds
    Click    css=[data-testid="mode-pvp"]
    FOR    ${wins}    IN RANGE    1    6
        Click    css=[data-testid="move-p"]
        Click    css=[data-testid="move-k"]
        ${expected_wins}=    Convert To String    ${wins}
        Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-one"]    ${expected_wins}
    END
    Page Text Should Be    css=[data-testid="game-result"]    Peli päättyi! Pelaaja 1 voitti.
    Wait For Elements State    css=[data-testid="move-k"]    disabled
    Sleep    2s
    Wait For Elements State    css=#menu-screen    hidden    timeout=100ms
    Page Text Should Be    css=[data-testid="game-result"]    Peli päättyi! Pelaaja 1 voitti.
    Wait For Elements State    css=#menu-screen    visible    timeout=3s
    Page Text Should Be    css=[data-testid="mode-pvp"] strong    Pelaa kahdestaan

Basic AI Game Shows Its Move And Allows Returning To Menu
    Click    css=[data-testid="mode-basic"]
    Click    css=[data-testid="move-k"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="opponent-move"]    paperi
    Page Text Should Be    css=[data-testid="score-player-one"]    0
    Page Text Should Be    css=[data-testid="score-player-two"]    1
    Click    css=[data-testid="back-to-menu"]
    Page Text Should Be    css=[data-testid="mode-pvp"] strong    Pelaa kahdestaan

Basic AI Game Ends When AI Wins Five Rounds
    Click    css=[data-testid="mode-basic"]
    Click    css=[data-testid="move-k"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-two"]    1
    Click    css=[data-testid="move-p"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-two"]    2
    Click    css=[data-testid="move-s"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-two"]    3
    Click    css=[data-testid="move-k"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-two"]    4
    Click    css=[data-testid="move-p"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="score-player-two"]    5
    Page Text Should Be    css=[data-testid="game-result"]    Peli päättyi! Tietokone voitti.
    Wait For Elements State    css=[data-testid="move-k"]    disabled

Improved AI Uses Player Move History
    Click    css=[data-testid="mode-improved"]
    Click    css=[data-testid="move-k"]
    Click    css=[data-testid="move-p"]
    Click    css=[data-testid="move-p"]
    Click    css=[data-testid="move-p"]
    Wait Until Keyword Succeeds    5s    100ms    Page Text Should Be    css=[data-testid="opponent-move"]    sakset
    Page Text Should Be    css=[data-testid="score-player-one"]    2
    Page Text Should Be    css=[data-testid="score-player-two"]    1
    Page Text Should Be    css=[data-testid="draw-count"]    1

Improved AI Game Ends When AI Wins Five Rounds
    Click    css=[data-testid="mode-improved"]
    FOR    ${round}    IN RANGE    1    8
        Click    css=[data-testid="move-k"]
        IF    ${round} < 7
            Wait For Elements State    css=[data-testid="move-k"]    enabled
        END
    END
    Wait For Elements State    css=[data-testid="game-result"]    visible
    Page Text Should Be    css=[data-testid="score-player-two"]    5
    Page Text Should Be    css=[data-testid="game-result"]    Peli päättyi! Parannettu tekoäly voitti.
    Wait For Elements State    css=[data-testid="move-k"]    disabled

*** Keywords ***
Page Text Should Be
    [Arguments]    ${selector}    ${expected}
    ${actual}=    Get Text    ${selector}
    Should Be Equal    ${actual}    ${expected}

Launch App
    ${url}=    Start Web App
    Set Suite Variable    ${APP_URL}    ${url}

Open App Page
    New Browser    chromium    headless=True
    New Page    ${APP_URL}
