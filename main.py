"""Scene-Locked: The Milo Animation Formula.

Writes the production formula for AI animation video of Milo the Orange
Cat and the Rain Lantern to /output/entry.txt (fallback: ./entry.txt).
"""

import os

ENTRY = (
    "LOCK (verbatim 1st):'Milo,small orange tabby,round head,amber eyes,"
    "cream muzzle/chest/paws,3 forehead stripes,nicked left ear,teal collar,"
    "brass bell,plump,short legs,bushy tail,2D cel.' "
    "TEMPLATE:[LOCK]+[action]+[shot]+'rainy night,wet stone,teal/amber,"
    "soft rim light,no text,one cat.' "
    "NEG:morph,extra limbs,collar change,3D,photo. "
    "CHAIN:1)4-view sheet Midjourney v6.1 --seed4217 --ar16:9. "
    "2)FLUX.1 1920x1080 16:9 frames+IP-Adapter sheet w.85 CFG3.5 steps28 "
    "seed4217+scene*10. "
    "3)Kling1.6 I2V 16:9 5s creativity.3 same seed,last frame seeds next clip. "
    "4)RIFE24>48fps,Topaz. "
    "SOUND:rain -18dB all scenes,piano C-E-G,bell on steps,lantern hum120Hz "
    "S4+,ElevenLabs Aria calm,1 line/scene. "
    "SCENES:S1 wide street,Milo enters,puddle mirror."
    "S2 close shakes rain,bell rings.S3 tracking to glow,alley."
    "S4 medium finds lantern under awning."
    "S5 close nudges lantern,glow blooms on fur."
    "S6 wide pull-back rests by lantern,sparkles. "
    "QC/scene:stripes3,ear nick,teal collar,proportions,rain dir;"
    "drift=regen seed+1."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1..1000"
    assert text.strip(), "entry must not be only whitespace"
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text, "entry must round-trip as UTF-8"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "wb") as fh:
            fh.write(data)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "wb") as fh:
            fh.write(data)

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
