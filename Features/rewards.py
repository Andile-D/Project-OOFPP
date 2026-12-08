""" 
These are the reward vouchers, the user is limited to 3 in total.
The vouchers are redeemable after successful streaks.
# Make vouchers stop after 3 takes.
"""
reward_1 = {"Store 1":"385682931"}
reward_2 = {"Store 2":"256789101"}
reward_3 = {"Store 3": "108910256"}

def voucher():
    reward_voucher = [reward_1, reward_2, reward_3]
    return voucher

#code for rewards for the complete items
import rewards, random

reward = random.choice(rewards.voucher_list)

print(f"Congratulations!!! redeem your voucher now {reward}")
