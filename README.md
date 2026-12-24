# PYTHOPOLY!
#### Video Demo:  https://youtu.be/BcyDUo5W9Rw
#### Description:
An implementation of the game, Monopoly, in Python.

For getting the board image, please look up the monopoly board image from wb.gov.in and save the image as monopoly.jpg, if not present in the folder already.
**<ins>Requirements:</ins>** You must install fpdf2 and tabulate, as given in requirements.txt of this project.

**<ins>A quick description of the game:</ins>** Monopoly is a classic trading game, in which the goal is to win the game by being the last one not bankrupt. Players move around the board, buy properties if they wish to, collect rent from other players landing on their properties, upgrade their properties by means of houses and hotels to collect more rent, mortgage and unmortgage their properties as and when required and trade properties and money with each other.

**<ins>For the official rules:</ins>** https://www.youtube.com/watch?v=dvHqVyxdWYU, https://902231.app.netsuite.com/core/media/media.nl?id=488686&c=902231&h=9fc37d8b226fe536bbfe&_xt=.pdf <br>
In my game, the rules are similar to the ones in the original game with the following differences: <br>
1. You may only roll the dice to try for doubles or stay in jail or pay to get out of jail. No other actions are allowed, and after rolling doubles you must roll again to move. Hoewever, you are allowed to trade properties with someone in jail when you are not in jail. <br>
2. While auctioning, the starting price is half the original price of the property to accelerate auctions. Players take turns - blue first, then green, then yellow and then red. <br>
3. You may buy houses, sell houses, mortgage and unmortgage properties, one at a time, *on your turn* only. This means that buildings may not be auctioned. <br>

**<ins>How To Play:</ins>**
1.At the start of the game, you will be asked to roll the dice. Press r to roll the dice. <br>
2. Depending on where you land, actions or choices will be presented to you. For example, if you land on an unowned property, you may buy it from the bank. If the property is owned, the money you owe is automatically deducted from your account.<br>
3. You may, on your turn, also upgrade your properties if you have a color set. Press b to build houses and hotels, and follow the instructions to build a house/hotel. Be sure to build evenly, since uneven building will not be accepted. The money is automatically deducted from your account.<br>
4. You may also sell your houses and hotels. Selling must be done evenly.<br>
5. If you wish to view your properties, press v. A table will appear, displaying your properties and their rents and other information in detail.<br>
6. If you roll doubles, you must roll again, but- three doubles rolled in succession will lead to your player sent instantly to Jail.<br>
7. While buying a property you will also be presented with a detailed display of its price, rent and other information.<br>
8. To mortgage properties, you must ensure that if your property is in a color set that you own, no buildings must be built on any of the properties in the set. Enter the serial number of the property you want to mortgage, and the amount will be credited to your account. Unmortgage mortgaged properties in the same way. <br>
9. If you wish to trade properties with another player, you MUST type in their name as Blue, Green, Yellow or Red. You will then be prompted to enter the serial numbers of each property, and you may press any alphabet to stop.You will be then asked for any amount you wish to trade, if not, enter 0. Invalid trades, such as attempts to loan money will not be allowed. <br>
10. If you land on a property and decide not to buy it, an auction will start for the property, you must make a starting bid more than half the original cost price. You may choose to exit, or skip bidding for the round. If all players skip or exit the auction ends and the property remains unsold. The highest bidder takes the property. You will not be allowed to bid more than the amount you already have. <br>
11. If you owe money and cannot pay, you will be forced to sell buildings, mortgage properties and sell any Get out of Jail Free cards till you can. If you still cannot pay the amount after every single option is exhausted, you go bankrupt. If you owe the bank, all your properties will be put up for auction. If you owe another player, that player takes everything you have. The player who gets your mortgaged properties may keep the mortgage or repay the mortgage. You then go bankrupt and are out of the game. <br>
12. You may choose to exit by pressing e in the start of your turn, or by pressing Ctrl+C or Ctrl+D. The exit will be put up for a vote. If only one player remains in the game the game automatically exits. If the votes are in favor of exiting, the game exits. The winner is declared, and the game ends. <br>
13. Play proceeds in the order Blue-Green-Yellow-Red. <br>

After your turn is done, view monopoly.pdf to see the current board state. It displays the board,the positions of each token, and any houses and hotels.<br>

**<ins>Some Known Errors/Discrepancies:</ins>**
1. Hotels on the Red Color set aren't visible, due to the hotels blending in with the color. <br>
2. Houses on the left and right side of the board are built horizontally, due to fpdf not allowing verticaL building, and multicell places the houses too far apart. <br>

For any questions, bugs found or suggestions to improve the game, please email me at vihaan.venkatesh@gmail.com. <br>













