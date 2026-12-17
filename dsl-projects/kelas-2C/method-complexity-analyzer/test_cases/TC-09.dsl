method cekAkses(aktif, admin, superUser) {
    var izin = 0;
    if (aktif == true) {
        if (admin == true) {
            if (superUser == true) {
                izin = 1;
            }
        }
    }
    return izin;
}