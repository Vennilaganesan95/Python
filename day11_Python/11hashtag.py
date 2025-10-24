# Hashtag Trend Tracker

# Step 1: Daily sets of hashtags
day1_tags = {"#AI", "#Python", "#DataScience"}
day2_tags = {"#Python", "#MachineLearning", "#AI"}
day3_tags = {"#Coding", "#JavaScript", "#Python"}

# Step 2: Combine all into a weekly trending set using update()
weekly_trends = set()
weekly_trends.update(day1_tags)
weekly_trends.update(day2_tags)
weekly_trends.update(day3_tags)

print("Weekly Trending Hashtags:", weekly_trends)

# Step 3: Find unique hashtags only used on one day
# We'll compare each day's set with the union of all other days
unique_day1 = day1_tags.difference(day2_tags.union(day3_tags))
unique_day2 = day2_tags.difference(day1_tags.union(day3_tags))
unique_day3 = day3_tags.difference(day1_tags.union(day2_tags))

print("\nUnique hashtags for Day 1:", unique_day1)
print("Unique hashtags for Day 2:", unique_day2)
print("Unique hashtags for Day 3:", unique_day3)
