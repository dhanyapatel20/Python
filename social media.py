import matplotlib.pyplot as plt

print("=" * 60)
print("📊 social media analysis")
print("=" * 60)

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

instagram = [12400, 15300, 13800, 16200, 18900, 24100, 21500]

youtube = [8900, 9200, 11400, 10800, 13200, 17600, 16100]

twitter = [6700, 7800, 6900, 8400, 9100, 7200, 6500]

tiktok = [19200, 21400, 18700, 22800, 27300, 31500, 28900]

platforms = {

"Instagram": (instagram, "#E1306C"),

"YouTube": (youtube, "#FF0000"),

"Twitter": (twitter, "#1DA1F2"),

"TikTok": (tiktok, "#000000"),

}

print("\n📈 weekly engagement trends:")
print(f"{"Platform":<12} {"Mon":>6} {"Tue":>6} {"Wed":>6} {"Thu":>6} {"Fri":>6} {"Sat":>6} {"Sun":>6}")
print("-" * 60)
totals={}
for name, (data,_) in platforms.items():
    total=sum(data)
    totals[name]=total
    row=f"{name:<12} " + " ".join(f"{val:>6}" for val in data) + f"  Total: {total}"
    print(row)

print("\n📊 rankings:")
for rank, (name, total) in enumerate(sorted(totals.items(), key=lambda x: x[1], reverse=True), 1):
    bar = "█" * (total // 10000)
    print(f"  {rank}. {name:<12}: {bar} {total}")

fig, axes = plt.subplots(2,2, figsize=(12,8))
fig.suptitle("Social Media Engagement Trends", fontsize=16, fontweight="bold")
fig.patch.set_facecolor("white")

ax1 = axes[0,0]
for name, (data, color) in platforms.items():
    ax1.plot(days, data, marker="o", label=name, color=color)
ax1.set_title("Daily Engagement Trends", fontsize=14, fontweight="bold")
ax1.set_xlabel("Day")
ax1.set_ylabel("Engagement")
ax1.legend(loc="upper left", fontsize=10)
ax1.grid(True,axis="y",alpha=0.3)
ax1.set_facecolor("white")

ax2 = axes[0,1]
names = list(totals.keys())
values = list(totals.values())
colors = [platforms[name][1] for name in names]
bars = ax2.bar(names, values, color=colors)
ax2.set_title("Total Weekly Engagement", fontsize=14, fontweight="bold")
ax2.set_ylabel("Total Engagement")
for bar, value in zip(bars, values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f"{value}", ha="center", va="bottom", fontsize=10)
ax2.set_facecolor("white")
ax2.grid(axis="y", alpha=0.3)

ax3 = axes[1,0]
weekday_avg = {}
weekend_avg = {}
for name, (data, _) in platforms.items():
    weekday_avg[name] = sum(data[:5]) / 5
    weekend_avg[name] = sum(data[5:]) / 2

x=range(len(platforms))
width=0.35
bars1 = ax3.bar([i - width/2 for i in x], weekday_avg.values(), width=width, label="Weekday Avg", color="#4CAF50")
bars2 = ax3.bar([i + width/2 for i in x], weekend_avg.values(), width=width, label="Weekend Avg", color="#FFC107")
ax3.set_title("Average Engagement by Day Type", fontsize=14, fontweight="bold")
ax3.set_xticks(list(x))
ax3.set_xticklabels(platforms.keys(), rotation=45, ha="right")
ax3.legend()
ax3.set_facecolor("white")
ax3.grid(axis="y", alpha=0.3)

ax4 = axes[1,1]
ax4.fill_between(days, instagram, color="#E1306C", alpha=0.3, label="Instagram")
ax4.fill_between(days, youtube, color="#FF0000", alpha=0.3, label="YouTube")
ax4.plot(days, instagram, color="#E1306C", marker="o")
ax4.plot(days, youtube, color="#FF0000", marker="o")
ax4.set_title("Instagram vs YouTube Engagement", fontsize=14, fontweight="bold")
ax4.set_ylabel("Engagement")
ax4.legend()
ax4.set_facecolor("white")
ax4.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("social_media_analysis.png", dpi=300)
print("\n📌analysis saved to 'social_media_analysis.png'")
plt.show()

top_platform = max(totals, key=totals.get)
top_day_tt=max(range(len(instagram)), key=lambda i: sum(platforms[name][0][i] for name in platforms))
print(f"\n🏆top platform: {top_platform}")
print(f"📅top day type: {top_day_tt}")