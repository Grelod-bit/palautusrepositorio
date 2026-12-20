*** Settings ***
Library    cli_library.py

*** Test Cases ***
Menu Offers All Game Modes
    ${output}=    Run Game With Inputs    q
    Should Contain    ${output}    (a) Ihmistä vastaan
    Should Contain    ${output}    (b) Tekoälyä vastaan
    Should Contain    ${output}    (c) Parannettua tekoälyä vastaan

Player-vs-player Mode Records Wins And Draws
    ${output}=    Run Game With Inputs    a    p    k    k    p    s    s    x    x    q
    Should Contain    ${output}    Pelitilanne: 1 - 1
    Should Contain    ${output}    Tasapelit: 1
    Should Contain    ${output}    Kiitos!

Player-vs-player Game Requires Three Wins And Two In A Row
    ${output}=    Run Game With Inputs    a    p    k    p    k    k    p    p    k    p    k    q
    Should Contain    ${output}    Pelitilanne: 3 - 1
    Should Contain    ${output}    Pelitilanne: 4 - 1
    Should Contain    ${output}    Pelaaja 1 voitti!

Basic AI Cycles Through Its Moves
    ${output}=    Run Game With Inputs    b    k    p    s    x    q
    Should Contain    ${output}    Tietokone valitsi: p
    Should Contain    ${output}    Tietokone valitsi: s
    Should Contain    ${output}    Tietokone valitsi: k
    Should Contain    ${output}    Pelitilanne: 0 - 3

Improved AI Uses The Recorded Move History
    ${output}=    Run Game With Inputs    c    k    p    p    p    x    q
    Should Contain    ${output}    Tietokone valitsi: s
    Should Contain    ${output}    Pelitilanne: 2 - 1
    Should Contain    ${output}    Tasapelit: 1

Improved AI Tied Top Counters Return Rock
    ${move}=    Improved Ai Tied K And S Move
    Should Be Equal    ${move}    k

Unknown Game Round Returns Not Found
    ${status}=    Unknown Game Round Status
    Should Be Equal As Integers    ${status}    404

Deleted Game Round Returns Not Found
    ${status}=    Deleted Game Round Status
    Should Be Equal As Integers    ${status}    404

Expired Game Round Returns Not Found
    ${status}=    Expired Game Round Status
    Should Be Equal As Integers    ${status}    404
