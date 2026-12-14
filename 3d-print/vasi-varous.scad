// Βάση βάρους για αισθητήρα 50 kg (μισή γέφυρα, 34 x 34 mm)
// Δύο κομμάτια: "base" (η θήκη που πατάει στο πάτωμα) και "cap" (το καπάκι όπου κάθεται το πόδι).
// Άνοιξε το αρχείο στο OpenSCAD (δωρεάν), άλλαξε τις παραμέτρους αν χρειάζεται,
// πάτα F6 και μετά File > Export > STL για κάθε κομμάτι (άλλαξε το part).

part = "base";        // "base", "cap" ή "both" (μόνο για προβολή)

// --- Αισθητήρας: μέτρα τον δικό σου με παχύμετρο ---
cell      = 34;       // πλευρά του τετράγωνου αισθητήρα (mm)
cell_t    = 7.8;      // πάχος του αισθητήρα (mm)
clr       = 0.3;      // ανοχή γύρω από τον αισθητήρα (mm)

// --- Πόδι της συσκευής ---
foot_d    = 40;       // διάμετρος του ποδιού (mm). Το καπάκι βγαίνει foot_d + 20

// --- Υπόλοιπα (συνήθως δεν τα αλλάζεις) ---
flange_h  = 4;        // πάχος βάσης
recess    = 26;       // κενό κάτω από το κέντρο του αισθητήρα (τετράγωνο)
recess_d  = 2;        // βάθος του κενού
nub_d     = 10;       // διάμετρος του «κουμπιού» που πιέζει το κέντρο
nub_h     = 2.5;      // ύψος του κουμπιού
cap_t     = 6;        // πάχος καπακιού
slot_w    = 10;       // πλάτος σχισμής για τα καλώδια

pocket    = cell + 2*clr;
cap_d     = max(60, foot_d + 20);
wall_d    = ceil(pocket*sqrt(2)) + 6;
fence_in  = cap_d + 4;
fence_out = fence_in + 8;
flange_d  = fence_out + 24;
wall_top  = flange_h + cell_t - 1.3;
cap_bot   = flange_h + cell_t + nub_h;
fence_top = cap_bot + 2.7;
$fn = 96;

module base() {
  difference() {
    union() {
      cylinder(d = flange_d, h = flange_h);
      cylinder(d = wall_d, h = wall_top);
      difference() {
        cylinder(d = fence_out, h = fence_top);
        translate([0, 0, -1]) cylinder(d = fence_in, h = fence_top + 2);
      }
    }
    // θέση αισθητήρα
    translate([-pocket/2, -pocket/2, flange_h]) cube([pocket, pocket, 50]);
    // κενό κάτω από το κέντρο, για να λυγίζει ελεύθερα
    translate([-recess/2, -recess/2, flange_h - recess_d]) cube([recess, recess, recess_d + 1]);
    // σχισμή καλωδίων προς +X, μέσα από τοίχωμα και φράχτη
    translate([0, -slot_w/2, flange_h - 1.5]) cube([flange_d, slot_w, 60]);
    // τρύπες για tie-wrap
    for (s = [-1, 1]) translate([flange_d/2 - 7 - 1.5, s*(slot_w/2 + 4) - 2.5, -1]) cube([3, 5, flange_h + 2]);
  }
}

module cap() {
  // τυπώνεται ανάποδα: η επίπεδη πλευρά (όπου κάθεται το πόδι) στην πλάκα του εκτυπωτή
  difference() {
    union() {
      cylinder(d = cap_d, h = cap_t);
      translate([0, 0, cap_t]) cylinder(d = nub_d, h = nub_h);
    }
    // σταυρός-οδηγός για να κεντράρεις το πόδι
    for (a = [0, 90]) rotate(a) translate([-foot_d/2, -0.6, -1]) cube([foot_d, 1.2, 1.6]);
    translate([0, 0, -1]) difference() { cylinder(d = foot_d + 1.2, h = 1.6); cylinder(d = foot_d - 1.2, h = 1.6); }
  }
}

if (part == "base") base();
else if (part == "cap") cap();
else { base(); translate([0, 0, cap_bot + cap_t]) rotate([180, 0, 0]) cap(); }
