web_signups = ["U101", "U102", "U103", "U101", "U104", "U105", "U102"]
mobile_signups = ["U103", "U105", "U106", "U107", "U106", "U108"]
banned_users = {"U104", "U107"}

web_signups_new = set(web_signups)
mobile_signups_new = set(mobile_signups)
print("Web signups:",web_signups_new)
print("Mobile signups:",mobile_signups_new)
print("Banned users:", banned_users)
both_platform = web_signups_new.intersection(mobile_signups_new)
print(f"Users who signed up on both platforms: {both_platform}")
only_mobile = mobile_signups_new.difference(web_signups_new)
print(f"Users only who signed up only on mobile: {only_mobile}")
users = web_signups_new.union(mobile_signups_new)
active_users = users.difference(banned_users)
print(f"All users except banned users: {active_users}")