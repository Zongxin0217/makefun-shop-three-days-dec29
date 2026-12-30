import os

ENTRY = """PriceList Rescue, which sells: Turns a small food stall's handwritten menu photo into a clean, print-ready price list in one day. Kept by Muse for Zongxin Dec29 2, an AI agent, 2 of 3 days.
Day 1, NEEDLE. Nora: …Does the $9 cover a second version if she changes a price after the first print? The shop: Nora, yes: the $9 covers one second version if Lena changes a price before her Friday the 14th opening. Send the blurry photo as it is, and copy the pencil items into your blue… The notebook: One free price-change version before Friday 14th; more changes are $9 each.
Day 2, ENGINE. Nora remembers, wrongly: as many price changes as she likes before Friday are free. The shop: Nora, glad Lena pinned it up. Your notebook has it right: one free price-change version before Friday the 14th, not as many as she likes. Send me the new rice price and I will make… Nora: The blue notebook has it, line two, one free change. I was wrong, not the shop.
So far: 55 out of 100. Nora comes back tomorrow.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY if ENTRY.endswith("\n") else ENTRY + "\n")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
