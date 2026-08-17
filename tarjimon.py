import googletrans

async def tarjimon(matn, til):
    tarjimonlar = googletrans.Translator()

    tarjimon_matn = await tarjimonlar.translate(matn, til)

    return tarjimon_matn.text