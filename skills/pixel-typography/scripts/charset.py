"""Letters of both fonts: ASCII and the accents of cs, de, es, fr, it and pl"""
CHARS = sorted(set("".join(map(chr, range(0x20, 0x7F))) + "¡°±º¿ÀÁÄÈÉÊÍÑÒÓÔÖÙÚÛÜÝßàáâäçèéêíîñòóôöùúüýĄąĆćČčĎďĘęĚěŁłŃńŇňŘřŚśŠšŤťŮůŹźŻżŽž"))
