# Black-box tests

### Testing outline

1. Blackbox tests are made according to the UML diagram.
2. Tests will consist of 3 types: 
    - Expected
    - Unexpected
    - Boundary

---

#### Movement

Expected: Move between range given by dice.<br>
Unexpected: Move outside of range given by dice.<br>
Boundary: Move backwards.<br>

Expected: Players are moving in order.<br>
Unexpected: Player who does not have their turn tries to move.<br>
Boundary: Player tries to move twice in one turn.<br>

Expected: When both dice roll, the player can move in a range from the lower number rolled and the higher number rolled.<br>
Expected: When both dice roll the same number it gives a range from 1 to the number rolled on both dice.<br>


#### Abilities

Expected: Project Manager uses ability on their turn.<br>
Unexpected: Project Manager tries to use ability on someone else's turn.<br>
Unexpected: Project Manager tries to use ability outside of special rooms.<br>

Expected: Developer uses ability when in room with cards that correspond.<br>
Unexpected: Developer tries to use ability outside of special rooms.<br>
Unexpected: Developer tries to work on 2 different card types (e.g. planning and testing card).<br>

Expected: Deployer picks up 2 cards instead of 1 and chooses between them.<br>

Expected: Tester nullifies bad chance card once per round.<br>
Unexpected: Tester attempts to nullify more than 1 card during a round.<br>

#### Card Pickups

Expected: Player picks up a card after moving, given they are outside of the special rooms and are not on a chance space.<br>
Unexpected: Player tries to pick up a card in a special room.<br>
Unexpected: Player tries to pick up a card on a chance space.<br>

####  Working on Cards

Expected: Players work on a card that corresponds to the special room they are in (e.g. testing card in testing room, planning card in planning room , etc).<br>
Unexpected: Player tries to work on a card that doesn't correspond to the room they are in.<br>
Unexpected: Player tries to work on a card when it is not their turn.<br>
Unexpected: Player tries to work on a card outside of any special room.<br>
Unexpected: Player tries to work on a card when they have no actions left in their turn.<br>

#### Rounds

Expected: Test that round count is going up after each round.<br>
Expected: Make sure game has ended after max round number has been reached.<br>
Expected: Check that order players go in is the same after a round.<br>
Expected: Check that round number is 1 when game starts.<br>

#### Chance Cards

**We don't currently have the chance cards done so tests for the chance cards will have to wait**