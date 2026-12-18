method evaluasiTransaksi(tipe, total) {
    var diskon = 0;
    if (total >= 1000) {
        diskon = 15;
    } else if (total >= 500) {
        diskon = 10;
    } else {
        diskon = 5;
    }
    switch (tipe) {
        case 1:
            diskon = diskon + 5;
            break;
        case 2:
            diskon = diskon + 10;
            break;
        default:
            diskon = diskon;
            break;
    }
    return diskon;
}