def irrigation_report(farm_name, daily_litres, limit_litres=8000.0):
    """Analyzes irrigation data and returns a formatted summary string"""
    farm_namef = f'{"Farm":12} : {farm_name}'
    days_recorded = f'{"Days":12} : {len(daily_litres)}'
    total = 0
    for temp in daily_litres:
        total += temp
    average = round(total / len(daily_litres), 1)
    average_usage = f'{"Average":12} : {average} L' 
    peak_usage = f'{"Peak usage":12} : {max(daily_litres)} L'
    lowest_usage = f'{"Lowest usage":12} : {min(daily_litres)} L'
    total_over_limit = 0
    for temp_over_limit in daily_litres:
        if temp_over_limit > limit_litres:
            total_over_limit += 1
    over_limit = f'{"Over-limit":12} : {total_over_limit}'
    daily_change_list = []
    for temp_change_list in range(1, len(daily_litres)):
        difference = daily_litres[temp_change_list] - daily_litres[temp_change_list-1]
        daily_change_list.append(round(float(difference), 1))
    daily_change = f'{"Daily change":12} : {daily_change_list}'

    return (
        f'{farm_namef}\n'
        f'{days_recorded}\n'
        f'{average_usage}\n'
        f'{peak_usage}\n'
        f'{lowest_usage}\n'
        f'{over_limit}\n'
        f'{daily_change}'
    )
print(irrigation_report("Kashkadarya Plot", [6000, 7500, 9200, 8100, 5400, 10000, 7000]))