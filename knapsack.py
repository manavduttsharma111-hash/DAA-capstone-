def knapsack(parcels, capacity):
    """0/1 Knapsack DP. Returns selected parcel list and DP table."""
    capacity=int(capacity)
    if capacity<0: raise ValueError("Capacity cannot be negative.")
    items=[(int(p["weight"]),int(p["value"]),p) for p in parcels]
    n=len(items); dp=[[0]*(capacity+1) for _ in range(n+1)]
    for i in range(1,n+1):
        weight,value,_=items[i-1]
        for cap in range(capacity+1):
            dp[i][cap]=dp[i-1][cap]
            if weight<=cap: dp[i][cap]=max(dp[i][cap],value+dp[i-1][cap-weight])
    selected=[]; cap=capacity
    for i in range(n,0,-1):
        if dp[i][cap]!=dp[i-1][cap]:
            weight,_,parcel=items[i-1]; selected.append(parcel); cap-=weight
    selected.reverse()
    return selected,dp
