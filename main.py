import os
# One sentence, 171/180 chars. Excuse + unexpected twist: the courier's own
# "blockers" outshine mine — standup-native vocabulary, concrete lift detail,
# no cat/alarm/smart-appliance cliche. Lands in one breath.
LINE = "Sorry I missed standup — the lift stalled between floors with a courier who spent twenty minutes explaining why my parcel was late, and his blockers were better than mine."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
