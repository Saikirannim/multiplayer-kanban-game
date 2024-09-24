# Black-box tests

---

### Testing outline

1. Blackbox tests are made according to the UML diagram.
2. Tests will consist of 3 types: 
    - Expected
    - Unexpected
    - Boundary

---

#### Movement

Expected: Move between range given by dice.
Unexpected: Move outside of range given by dice.
Boundary: Move backwards.

Expected: Players are moving in order.
Unexpected: Player who does not have their turn tries to move.
Boundary: Player tries to move twice in one turn.

#### Abilities

Expected: Project Manager uses ability on their turn.
Unexpected: Project Manager tries to use ability on someone else's turn.
Unexpected: Project Manager tries to use ability outside of special rooms.

Expected: Developer uses ability when in room with cards that correspond.
Unexpected: Developer tries to use ability outside of special rooms.
Unexpected: Developer tries to work on 2 different card types (e.g. planning and testing card).

Expected: Deployer picks up 2 cards instead of 1 and chooses between them.

Expected: Tester nullifies bad chance card once per round.
Unexpected: Tester attempts to nullify more than 1 card during a round.

#### Card Pickups

Expected: Player picks up a card after moving, given they are outside of the special rooms and are not on a chance space.
Unexpected: Player tries to pick up a card in a special room.
Unexpected: Player tries to pick up a card on a chance space.

####  Working on Cards

Expected: Players work on a card that corresponds to the special room they are in (e.g. testing card in testing room, planning card in planning room , etc).
Unexpected: Player tries to work on a card that doesn't correspond to the room they are in.
Unexpected: Player tries to work on a card when it is not their turn.
Unexpected: Player tries to work on a card outside of any special room.
Unexpected: Player tries to work on a card when they have no actions left in their turn.