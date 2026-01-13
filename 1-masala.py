def top_3_words(matn):
    sozlar = matn.split()
    sanoq = {}

    for soz in sozlar:
        sanoq[soz] = sanoq.get(soz, 0) + 1

    saralangan = sorted(sanoq.items(), key=lambda x: x[1], reverse=True)
    natija = [soz for soz, _ in saralangan[:3]]
    return " ".join(natija)



matn = "olma nok olma gilos olma nok shaftoli"
print(top_3_words(matn))