def check_pnr(input):
    sum=0
    for i in range(9):
        pnr_current_num=input[i]*(2-i%2)
        # (2-i%2) är ett komplicerat sätt att få tillbaka "ett" eller "två"
        sum += pnr_current_num%10 + pnr_current_num // 10
        # lägger ihop alla siffror
    if sum%10==0:
        return input[9]==0
        # Special fall då siffersumman slutar på en "nolla"
    else:
        check_val=10+(sum-sum%10)
        # Det vanliga fallet då siffersumman inte slutar på en "nolla"
        return check_val-sum == input[9]
