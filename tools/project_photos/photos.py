"""Which photos each completed building's page shows, in order, and where each came from.

Sources (30 Dec 2026):
  old  the photo library of the previous lvllc.com (this repository at commit f9b82bc, static/images/projects/<folder>/)
  rdb  Six Peak Dropbox, Investments/Los Angeles/Closed/Reading 8833/Photos/8833-Reading-Ave-1/   (800 pixels wide; no larger copies on file)
  bdb  Six Peak Dropbox, Investments/Los Angeles/Closed/Bonner 5544/Photos/Professional Photos/WEB/Outdoors _ Web/
  bdn  Six Peak Dropbox, Investments/Los Angeles/Closed/Bonner 5544/Photos/Completed Photos/
  odb  Six Peak Dropbox, Investments/Los Angeles/Closed/Melrose 4918/Photos/Professional Photos/Building Exterior/   (Melrose 4918 is the Oxford building)
  clk  The Clark (5365 Crenshaw), 'Phase 1 Presentations' photo selects of 20 December 2026, photographs by Daniel Rhone   (added 31 Dec 2026)

Each entry: (source, file, caption, alt text). Groups print in the order given.
Left out on purpose: laundry closets, empty garages, bike rooms, mail rooms, near-duplicate angles, aerials with a map pin drawn on them,
and the Bonner photo of the operator's sign.
"""
B, S, A = 'The building', 'Shared spaces', 'Apartments'

PHOTOS = {
    'crenshaw': ('crenshaw', [
        # the page's large photo at the top is TheClark_EAST-elevation_DSF9829.jpg, cropped by tools/project_photos/crenshaw_hero.py
        (B, [('clk', 'TheClark - Photo Selects - Corner - NORTH-EAST/TheClark_NORTH-EAST-corner_DSF0001.jpg', 'Upper floors and roof deck', 'The upper floors of Crenshaw stepping back to a roof deck with red railings'),
             ('clk', 'TheClark - Photo Selects - Corner - SOUTH-EAST/TheClark_SOUTH-EAST-corner_DSF9878.jpg', 'Corner glazing', 'Looking up at the glazed corner of Crenshaw, with red balconies against a deep blue sky'),
             ('clk', 'TheClark - Photo Selects - Corner - NORTH-EAST/TheClark_NORTH-EAST-corner_DSF9886.jpg', 'From the street corner', 'Looking up at Crenshaw from the corner: white walls, orange panels and red balconies'),
             ('clk', 'TheClark - Photo Selects - Elevation - SOUTH/TheClark_SOUTH-elevation_DSF9812.jpg', 'Balconies on 54th Street', 'Two balconies with patterned steel railings on the 54th Street side'),
             ('clk', 'TheClark - Photo Selects - Elevation - SOUTH/TheClark_SOUTH-elevation_DSF9897.jpg', 'Balconies from below', 'A stack of red balconies with patterned railings, seen from the sidewalk'),
             ('clk', 'TheClark - Photo Selects - Elevation - EAST/TheClark_EAST-elevation_DSF9823.jpg', 'Crenshaw Boulevard front', 'The Crenshaw Boulevard front, six stories with balconies at every floor')]),
        (S, [('clk', 'TheClark - Photo Selects - Amenity-Room/TheClark_Amenity-Room_NEcorner_DSF0601.jpg', 'Amenity room', 'Amenity room with a wood ceiling, deep blue walls and a glass door onto a balcony'),
             ('clk', 'TheClark - Photo Selects - Amenity-Room/TheClark_Amenity-Room_SEcorner_DSF0607.jpg', 'Amenity room kitchen', 'Amenity room kitchen with a long counter and a tiled back wall'),
             ('clk', 'TheClark - Photo Selects - Amenity-Room/TheClark_Amenity-Room_Deck_WEST-view_DSF0625.jpg', 'Looking west from the deck', 'Palm trees to the horizon, seen from the amenity deck')]),
        (A, [('clk', 'TheClark - Photo Selects - Unit 411/TheClark_Unit411_Kitchen_DSF0280.jpg', 'Kitchen', 'Apartment kitchen with pale wood cabinets, a gas range and a door onto a balcony'),
             ('clk', 'TheClark - Photo Selects - Unit 310/TheClark_Unit310_MainRoom_SEcorner_DSF0247.jpg', 'Kitchen and living room', 'Apartment living room with a kitchen along one wall and a large window'),
             ('clk', 'TheClark - Photo Selects - Unit 503/TheClark_Unit503_MainRoom_SEcorner_DSF0311.jpg', 'Corner apartment', 'Corner living room with floor-to-ceiling glass on two sides'),
             ('clk', 'TheClark - Photo Selects - Unit 503/TheClark_Unit503_Balcony_SOUTH-EAST-view_Crenshaw-Blvd_DSF0327.jpg', 'Crenshaw Boulevard and the Metro K Line', 'Crenshaw Boulevard from a fifth-floor balcony, with a Metro K Line train passing'),
             ('clk', 'TheClark - Photo Selects - Unit 503/TheClark_Unit503_Balcony_EAST-view_DTLA_DSF1747.jpg', 'Downtown from the fifth floor', 'The downtown Los Angeles skyline and the mountains, seen from a fifth-floor balcony')])]),
    'berryman-1': ('berryman1', [
        (B, [('old', '2.jpg', 'Street front at dusk', 'Berryman I street front at dusk: four stories of dark and white panels with lit balconies'),
             ('old', '4.jpg', 'From the corner at dusk', 'Berryman I at dusk seen from an angle, with lit balconies and the entry below'),
             ('old', '15.jpg', 'Street front by day', 'Berryman I street front in daylight: dark and white panels over a glazed ground floor')]),
        (S, [('old', '3.jpg', 'Roof deck at dusk', 'Roof deck at dusk with a fire pit, seating and string lights'),
             ('old', '7.jpg', 'Roof deck', 'Roof deck by day with a fire table, planters and string lights'),
             ('old', '6.jpg', 'Roof deck lawn', 'Roof deck with lounge chairs on a lawn and a fire table'),
             ('old', '11.jpg', 'Covered terrace', 'Covered terrace with a sofa and chairs beside sliding glass doors'),
             ('old', '12.jpg', 'Shared lounge and dining room', 'Shared lounge with a long dining table and a kitchen behind it')]),
        (A, [('old', '8.jpg', 'Kitchen', 'Apartment kitchen with white cabinets and bar stools'),
             ('old', '14.jpg', 'Kitchen and stair', 'Apartment kitchen island and dining table with a stair to the upper level'),
             ('old', '13.jpg', 'Living room', 'Apartment living room with a sofa and a stair with steel railings'),
             ('old', '9.jpg', 'Bedroom', 'Bedroom with a bed and a sliding glass door onto trees')])]),
    'berryman-2': ('berryman2', [
        (B, [('old', '1.jpg', 'Street front at dusk', 'Berryman II street front at dusk: a grey and black four-story building with lit windows'),
             ('old', '4.jpg', 'From the corner at dusk', 'Berryman II at dusk from the opposite corner, with the garage entry below'),
             ('old', '8.jpg', 'By day', 'Berryman II in daylight from the street corner'),
             ('old', '5.jpg', 'Entry', 'Entry walk to the front doors, with the address 4367 above'),
             ('old', '7.jpg', 'From above at dusk', 'Berryman II at dusk seen from above, among neighboring apartment buildings'),
             ('old', '13.jpg', 'From above', 'Berryman II seen from above in daylight, from across the street')]),
        (S, [('old', '6.jpg', 'Open-air walkways', 'Open-air walkways with steel railings around a central light court'),
             ('old', '9.jpg', 'Lounge', 'Lounge with a fireplace, a television and seating'),
             ('old', '10.jpg', 'Roof deck', 'Roof deck with a sofa, bar tables and planters'),
             ('old', '11.jpg', 'Roof deck loungers', 'Roof deck with a row of lounge chairs and a view over the neighborhood')]),
        (A, [('old', '12.jpg', 'Bedroom', 'Bedroom with a bed and sunlight on the wall')])]),
    'reading': ('reading', [
        (B, [('rdb', '023-8833-Reading-Ave_Exterior_001.jpg', 'From across the street', 'Reading from across the street: five stories of blue tile with orange window frames and white end walls'),
             ('rdb', '024-8833-Reading-Ave_Exterior_002.jpg', 'The corner', 'Reading from the street corner, closer in'),
             ('rdb', '026-8833-Reading-Ave_Exterior_004.jpg', 'Street front', 'Reading street front: blue tile with orange window frames'),
             ('rdb', '028-8833-Reading-Ave_Exterior_006.jpg', 'Entry', 'Front entry with the address 8833 above glass doors and planters')]),
        (S, [('rdb', '012-8833-Reading-Ave_Ammenities_012.jpg', 'Roof deck', 'Roof deck with a shade sail, grill and seating'),
             ('rdb', '014-8833-Reading-Ave_Ammenities_014.jpg', 'Roof deck loungers', 'Roof deck with lounge chairs, planters and string lights'),
             ('rdb', '016-8833-Reading-Ave_Ammenities_016.jpg', 'Roof deck fire pit', 'Roof deck seating around a fire table under string lights'),
             ('rdb', '009-8833-Reading-Ave_Ammenities_009.jpg', 'Courtyard', 'Courtyard with seating below steel stairs and walkways'),
             ('rdb', '006-8833-Reading-Ave_Ammenities_006.jpg', 'Lounge', 'Lounge with sofas and chairs beside a glass wall'),
             ('rdb', '008-8833-Reading-Ave_Ammenities_008.jpg', 'Community kitchen', 'Community room with a long dining table and a kitchen along the wall'),
             ('rdb', '003-8833-Reading-Ave_Ammenities_003.jpg', 'Lobby', 'Lobby with a long cushioned bench against a wood wall')]),
        (A, [('old', '11.jpg', 'Bedroom', 'Bedroom with a bed, a side table and a window')])]),
    'wilton': ('wilton', [
        (B, [('old', '3.jpeg', 'From above at dusk', 'Wilton at dusk seen from above, with the Hollywood Hills behind'),
             ('old', '1.jpeg', 'From the corner', 'Wilton in daylight from above the street corner: a white facade with a dark blue stair tower'),
             ('old', '6.png', 'Toward the hills', 'Wilton from above with the Hollywood Hills behind it')]),
        (S, [('old', '8.png', 'Roof deck', 'Roof deck with a grill, planters and a view of the Hollywood Hills'),
             ('old', '10.jpeg', 'Roof deck by day', 'Roof deck with dining tables, a grill and palm trees beyond'),
             ('old', '9.jpeg', 'Lounge', 'Lounge with a curved sofa opening onto a terrace')]),
        (A, [('old', '14.jpeg', 'Kitchen', 'Apartment kitchen with white cabinets and a dining table'),
             ('old', '15.jpeg', 'Living room', 'Apartment living room with a brown sofa and the kitchen behind'),
             ('old', '7.jpeg', 'Range and cabinets', 'Apartment kitchen with a gas range and white cabinets')])]),
    'venice': ('venice', [
        (B, [('old', '5.jpg', 'From above', 'Venice seen from above, with the roof deck and the open courtyard'),
             ('old', '1.jpg', 'From Venice Boulevard', 'Venice from across Venice Boulevard: four stories of white and black panels behind street trees'),
             ('old', '4.jpg', 'Directly overhead', 'Venice from directly overhead: the roof deck, lawn and walkways crossing the courtyard')]),
        (S, [('old', '8.jpg', 'Courtyard', 'Open courtyard with a round planter and walkways above'),
             ('old', '9.jpg', 'Courtyard planter', 'Round concrete planter in the courtyard beneath steel walkways'),
             ('old', '6.jpg', 'Roof deck lawn', 'Roof deck with a lawn and lounge chairs'),
             ('old', '7.jpg', 'Roof deck', 'Roof deck lawn with lounge chairs and striped cushions'),
             ('old', '10.jpg', 'Lobby', 'Lobby corridor with package lockers and a mural')]),
        (A, [('old', '15.jpg', 'Living room and kitchen', 'Apartment living room with a dining table and kitchen'),
             ('old', '12.jpg', 'Bedroom', 'Bedroom with a bed and closet doors')])]),
    'oxford': ('oxford', [
        (B, [('odb', 'DJI_0549.jpg', 'From above at sunset', 'Oxford seen from above at sunset: seven stories of dark grey and white with balconies on the street corner'),
             ('odb', 'DJI_0572.jpeg', 'At night, toward downtown', 'Oxford lit at night seen from above, with the downtown Los Angeles skyline in the distance'),
             ('odb', 'DJI_0559.jpg', 'From above by day', 'Oxford seen from above in daylight from the street corner')]),
        (S, [('old', '4.jpg', 'Roof deck at sunset', 'Roof deck at sunset with a cantilevered umbrella, dining tables and seating'),
             ('old', '5.jpg', 'Roof deck', 'Roof deck with umbrellas, dining tables and a grill'),
             ('old', '6.jpg', 'Terrace', 'Terrace with a fire table and chairs'),
             ('old', '7.jpg', 'Courtyard', 'Courtyard with string lights, planters and cafe tables'),
             ('old', '9.jpg', 'Lounge', 'Lounge with sofas, a dining table and floor-to-ceiling windows'),
             ('old', '10.jpg', 'Lounge and dining', 'Lounge with long dining tables and floor-to-ceiling windows')]),
        (A, [('old', '13.jpg', 'Bedroom', 'Bedroom with a bed, a desk and a window'),
             ('old', '15.jpg', 'Bedroom with balcony', 'Room with sliding glass doors onto a balcony'),
             ('old', '12.jpg', 'Balcony view', 'Balcony with a table and chairs overlooking the neighborhood')])]),
    'kenmore': ('kenmore', [
        (B, [('old', '2.jpg', 'Street front', 'Kenmore street front: a three-story white and dark green building behind concrete planters'),
             ('old', '3.jpg', 'From the street', 'Kenmore from across the street, with the driveway at the right'),
             ('old', '4.jpg', 'Entry', 'Entry with the address 1164 on a board-formed concrete wall'),
             ('old', '5.jpg', 'Planters and drive', 'Board-formed concrete planters along the paved drive')]),
        (S, [('old', '7.jpg', 'Community room', 'Community room with a dining table, cactus and blue tile kitchen'),
             ('old', '6.jpg', 'Community room entry', 'Community room sign on a concrete wall, with the kitchen seen through the door')]),
        (A, [('old', '12.jpg', 'Kitchen', 'Apartment kitchen with white cabinets and a dining table'),
             ('old', '9.jpg', 'Living room and balcony', 'Living room opening onto a balcony with a steel railing'),
             ('old', '10.jpg', 'Bedroom', 'Bedroom with a bed and two windows'),
             ('old', '15.jpg', 'Balcony', 'Balcony with a steel railing and a view down the street')])]),
    'bonner': ('bonner', [
        (B, [('bdn', '20200807_BNR_Edited-5.jpg', 'Street front at dusk', 'Bonner at dusk from the street: a white four-story building lit at the base'),
             ('bdn', '20200807_BNR_Edited-4.jpg', 'From above', 'Bonner seen from above the street, with the entry court below'),
             ('bdn', '20200807_BNR_Edited-6_AC.jpg', 'At night', 'Bonner at night from the street, lit from below'),
             ('bdn', '20200807_BNR_Edited-2.jpg', 'Facade', 'Bonner facade detail: white panels, ribbed metal and angled window surrounds'),
             ('bdn', '20200807_BNR_Edited.jpg', 'Windows', 'Looking up at rows of angled window surrounds on the white facade'),
             ('bdb', '2020_Ollie_North_Hollywood_Outdoors_62_Final.jpg', 'From the corner', 'Bonner in daylight from the street corner')]),
        (S, [('bdb', '2020_Ollie_North_Hollywood_Outdoors_30_Final.jpg', 'Courtyard', 'Paved courtyard with dining tables, an umbrella and an outdoor kitchen'),
             ('bdb', '2020_Ollie_North_Hollywood_Outdoors_35_Final.jpg', 'Courtyard dining', 'Courtyard dining table set beside an outdoor grill'),
             ('bdb', '2020_Ollie_North_Hollywood_Outdoors_34_Final.jpg', 'Courtyard planting', 'Courtyard planting bed with dining tables and an umbrella beyond')]),
        (A, [('old', '6.jpg', 'Kitchen', 'Apartment kitchen with white cabinets and a wood dining table'),
             ('old', '9.jpg', 'Living room', 'Living room with a sofa, armchair and wall-mounted television'),
             ('old', '11.jpg', 'Living and dining', 'Living room with sofas and a dining area, the kitchen beyond'),
             ('old', '10.jpg', 'Living room and stair', 'Living room with a sofa beside a stair')])]),
}
