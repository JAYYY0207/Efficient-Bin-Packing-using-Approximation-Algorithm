def bin_packing(items, bin_capacity):
    # Step 1: Sort items in decreasing order
    items.sort(reverse=True)

    bins = []

    # Step 2: Place each item into the first bin where it fits
    for item in items:
        placed = False

        for i in range(len(bins)):
            if bins[i] + item <= bin_capacity:
                bins[i] += item
                placed = True
                break

        # Step 3: If item doesn't fit, create a new bin
        if not placed:
            bins.append(item)

    return bins


# Input
n = int(input("Enter number of items: "))

items = list(map(int, input("Enter item sizes: ").split()))

capacity = int(input("Enter bin capacity: "))

# Apply First Fit Decreasing
bins = bin_packing(items, capacity)

print("\nNumber of bins used:", len(bins))

print("Bins:")
for i in range(len(bins)):
    print("Bin", i + 1, "used capacity:", bins[i])