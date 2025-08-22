def generate_lyrics(genre: str, vibe: str, refs: list[str], length_sec: int, age_target: str|None):
    base=f"A {genre} song with a {vibe} feel"
    if age_target: base+=f" for {age_target}"
    if refs: base+=f", inspired by {', '.join(refs)} (vibe only)"
    text=f"{base}\n\nVerse:\nla la la\n\nChorus:\nna na na"
    return {"text": text, "sections":[{"name":"Verse","lines":["la la la"]},{"name":"Chorus","lines":["na na na"]}]}