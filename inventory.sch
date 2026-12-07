/* PITCH - inventory declarations */

room Inventory {
    object sketch;
    object photo;
    object wool;
    object sheet;
    object frames;
    // the picture of an empty pocket (see ResRoom::inventoryHandler)
    object nothing;
    script combine();
}
