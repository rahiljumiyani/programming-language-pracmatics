method prosesKompleks(a, b, c, d, a) {
    var r = 0;
    var z = 0;
    if (a > 0) {
        if (b > 0) {
            if (c > 0) {
                r = 1;
            }
        }
    }
    if (d == 1) { r = 2; }
    if (d == 2) { r = 3; }
    if (d == 3) { r = 4; }
    if (d == 4) { r = 5; }
    if (d == 5) { r = 6; }
    if (d == 6) { r = 7; }
    if (d == 7) { r = 8; }
    return r;
}