# Sant Antoni '87 - test 22.1: Pepe's finca, the trees and the broken cars

**22.1 fixes the wrong squares in test 22:** the palm trees in fields, the
holes in the farmland and the houses on the road. An old list of map
edits from the first traced map, made before the map was redesigned, was
being laid over the new map by mistake. Only your own edits from the map
editor are applied now. Everything below is the same as test 22.

Your map editor layout is built in, and the new trees and the workshop
have pictures of their own in the game now. Still seven banks: A, B, C,
D, M, N and O.

- **Big olive trees:** the 2×2 trees with silvery canopies and twisted
  trunks, where you put them round the finca and up the north.
- **Almond trees:** pink and white blossom, scattered over the farmland.
- **Pepe's workshop:** the corrugated roof and the roller door you
  painted at the finca. It's solid: you can't drive into it.
- **Broken cars:** your five are there, two at the finca and three by the
  track up to the north. Like the other wrecks, they appear when you come
  near, and the tow truck can take them.
- **Your roads and woods:** the new track and road across the middle of
  the north, the woods, the rocks, and the road and the track you ran off
  the top of the map.
- **The roads off the top are closed:** the squares you marked
  "restricted" stop cars ("NO CARS: WALK ON"), so you can't drive off the
  edge of the map. You can walk up them, and a motorbike still goes
  anywhere.
- **Pepe and the fan belt** have moved, because you built the farmhouse
  where they were standing. Pepe is just to the right of the farmhouse
  now, and the fan belt is just below it.

![Pepe's finca: the workshop, the big olives, two broken cars](sa22-finca.png)
![The north: almond trees and three broken cars by the track](sa22-north.png)
![The road off the top of the map: closed to cars](sa22-closed.png)

## How the room was made
Bank A had no space for seven more tiles. Two things moved to bank C:
the start-up code that builds the lookup tables, and the copy of the
interrupt handlers. Bank A now reads the handlers out of bank C when the
game starts. Bank C has about 340 bytes left.

## In BeebEm
The bottom panel still won't show in BeebEm (it doesn't copy the
split-screen trick accurately). b2, jsbeeb and beebjit all show it.

## Coming next
The eighth bank for the story code, then the club money (Xavi and
Monsieur Laurent), the jail break and taking Glory's.
