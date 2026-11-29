// acoh7.pov - seven acetic acid molecules in a shape of heptagon
// Render: povray +Iacoh7.pov +A

#include "babel_povray3.inc"
#declare AcOH_raw = union {
  #include "acoh.pov"
}

#declare AcOH = object {
  AcOH_raw
}

// heptagon layout
#declare N = 7;          
#declare R = 8;          

#declare i = 0;
#while (i < N)
  #declare phi = 360 * i / N;            // angle of i-th vertex in degrees 
  object {
    AcOH
    rotate  z * phi                      // same orientation relative to centre for all
    translate <R*cos(radians(phi)), R*sin(radians(phi)), 0>
  }
  #declare i = i + 1;
#end

// scene
background { color White}

camera {
  location <0, 0, -25>
  look_at  <0, 0, 0>
  up <0, 1, 0>
  right <1, 0, 0>
}

light_source {<50, 100, -80> color White}
light_source {<100, 50, 80> color Blue}

