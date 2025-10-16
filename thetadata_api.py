import time
import traceback

import numpy
import numpy as np
from PIL import Image, ImageEnhance

from datetime import date, datetime, timedelta

import pytz
import requests
import matplotlib.pyplot as plt

def get_stock_dates():
    url = "http://127.0.0.1:25510/v2/list/dates/stock/quote"
    querystring = {
        "root": "AAPL"
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()

def get_america_eastern_time():
    local_time = datetime.now()
    local_tz = pytz.timezone('Asia/Singapore')
    local_time_with_tz = local_tz.localize(local_time)
    eastern_tz = pytz.timezone('America/New_York')
    eastern_time = local_time_with_tz.astimezone(eastern_tz)
    return eastern_time


def get_expirations_list(symbol):
    url = "http://127.0.0.1:25510/v2/list/expirations"
    querystring = {"root": symbol}

    headers = {
        'Accept': 'application/json',
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Connection': 'keep-alive',
        'Host': '127.0.0.1:25510',
        'Origin': 'https://http-docs.thetadata.us',
        'Sec-Ch-Ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
        'Sec-Ch-Ua-Mobile': '?0',
        'Sec-Ch-Ua-Platform': '"Windows"',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'cross-site',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as errh:
        print(f"Http Error: {errh}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Error Connecting: {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Timeout Error: {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Something went wrong: {err}")
    except ValueError as verr:
        print(f"JSON decoding error: {verr}")

def get_nearest_future_expirations(symbol, current_date):
    current_date_int = int(current_date)
    dates = get_expirations_list(symbol)["response"]
    future_dates = [(date(int(str(d)[:4]), int(str(d)[4:6]), int(str(d)[6:])), d)
                    for d in dates if d >= current_date_int]
    future_dates.sort(key=lambda x: x[0])
    # print(future_dates)
    if len(future_dates) >= 1:
        nearest_future_date = future_dates[0][0]
        next_future_date = future_dates[1][0] if len(future_dates) > 1 else None
        return nearest_future_date.strftime('%Y%m%d'), next_future_date.strftime('%Y%m%d')
    return None, None

def get_nearest_past_date(symbol, current_date):
    current_date_int = int(current_date)
    dates = get_expirations_list(symbol)["response"]
    past_dates = [(date(int(str(d)[:4]), int(str(d)[4:6]), int(str(d)[6:])), d)
                    for d in dates if d < current_date_int]
    past_dates.sort(key=lambda x: x[0])
    if len(past_dates) >= 1:
        nearest_past_date = past_dates[-1][0]
        return nearest_past_date.strftime('%Y%m%d')
    return None

def get_bulk_snapshot_greeks(symbol, exp):
    url = "http://127.0.0.1:25510/v2/bulk_snapshot/option/greeks"
    querystring = {
        "root": symbol,
        "exp": exp
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()

def get_bulk_snapshot_greeks_second_order(symbol, exp):
    url = "http://127.0.0.1:25510/v2/bulk_snapshot/option/greeks_second_order"
    querystring = {
        "root": symbol,
        "exp": exp
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()

def get_bulk_snapshot_open_interest(symbol, exp):
    url = "http://127.0.0.1:25510/v2/bulk_snapshot/option/open_interest"
    querystring = {
        "root": symbol,
        "exp": exp
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()


def get_bulk_snapshot_ohlc(symbol, exp):
    url = "http://127.0.0.1:25510/v2/bulk_snapshot/option/ohlc"
    querystring = {
        "root": symbol,
        "exp": exp
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()


def get_bulk_hist_all_greeks(symbol, exp, start_date, end_date, ivl=60000):
    url = "http://127.0.0.1:25510/v2/bulk_hist/option/all_greeks"
    querystring = {
        "root": symbol,
        "exp": exp,
        "start_date": start_date,
        "end_date": end_date,
        "ivl": ivl
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()


def get_bulk_hist_open_interest(symbol, exp, start_date, end_date, ivl=60000):
    url = "http://127.0.0.1:25510/v2/bulk_hist/option/open_interest"
    querystring = {
        "root": symbol,
        "exp": exp,
        "start_date": start_date,
        "end_date": end_date,
        "ivl": ivl
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()


def get_bulk_hist_ohlc(symbol, exp, start_date, end_date, ivl=60000):
    url = "http://127.0.0.1:25510/v2/bulk_hist/option/ohlc"
    querystring = {
        "root": symbol,
        "exp": exp,
        "start_date": start_date,
        "end_date": end_date,
        "ivl": ivl
    }
    headers = {"Accept": "application/json"}
    response = requests.get(url, headers=headers, params=querystring)
    return response.json()


def get_live_plt_data(symbol):
    eastern_time = get_america_eastern_time()
    eastern_date = eastern_time.date()
    eastern_date_str = eastern_date.strftime('%Y%m%d')
    nearest_expiration, next_expiration = get_nearest_future_expirations(symbol, eastern_date_str)
    nearest_past_expiration = get_nearest_past_date(symbol, eastern_date_str)
    trading_date_list = get_stock_dates()
    last_trading_date = trading_date_list["response"][-1]

    stats = {}
    latest_strike_list = []
    time_list = []
    time_call_volume_list = []
    time_put_volume_list = []
    call_gamma_list = []
    put_gamma_list = []
    call_delta_list = []
    put_delta_list = []
    call_strike_list = []
    put_strike_list = []
    call_latest_volume_list = []
    put_latest_volume_list = []

    start_date = eastern_date_str
    end_date = eastern_date_str
    time_start = 34200000
    time_end = 57540000
    time_step = 60000
    time_volume_dictionary = {}
    midnight_eastern = eastern_time.replace(hour=0, minute=0, second=0, microsecond=0)
    delta = eastern_time - midnight_eastern
    milliseconds_since_midnight = int(delta.total_seconds() * 1000)

    for i in range(time_start, time_end + 1, time_step):
        if i not in time_volume_dictionary:
            time_volume_dictionary[i] = {'C': 0, 'P': 0}

    data_source = 0
    try:
        if milliseconds_since_midnight < 32400000:
            data_source = 2
            start_date = (eastern_date - timedelta(days=1)).strftime('%Y%m%d')
            end_date = (eastern_date - timedelta(days=1)).strftime('%Y%m%d')
            print(data_source, symbol, eastern_date_str, nearest_past_expiration, start_date, end_date, last_trading_date)
            all_greeks = get_bulk_hist_all_greeks(symbol, nearest_past_expiration, start_date, end_date)[
                "response"]
            open_interest = get_bulk_hist_open_interest(symbol, nearest_past_expiration, start_date, end_date)[
                "response"]
            ohlc = get_bulk_hist_ohlc(symbol, nearest_past_expiration, start_date, end_date)["response"]
        elif milliseconds_since_midnight <= 57700000:
            data_source = 1
            start_date = eastern_date_str
            end_date = eastern_date_str
            print(data_source, symbol, eastern_date_str, nearest_expiration, start_date, end_date, last_trading_date)
            all_greeks = get_bulk_hist_all_greeks(symbol, nearest_expiration, start_date, end_date)[
                "response"]
            open_interest = get_bulk_hist_open_interest(symbol, nearest_expiration, start_date, end_date)[
                "response"]
            ohlc = get_bulk_hist_ohlc(symbol, nearest_expiration, start_date, end_date)["response"]
        # nearest_expiration, next_expiration = get_nearest_future_expirations(symbol, start_date) nearest_past_expiration
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        filename, line_number, function_name, text = tb[-1]
        print(f"An error occurred: {e}")
        print(
            f"Error in file: {filename}, line number: {line_number}, function name: {function_name}, code line: {text}")
        try:
            data_source = 2
            start_date = last_trading_date
            end_date = last_trading_date
            # print(symbol, eastern_date_str, nearest_past_expiration, start_date, end_date, last_trading_date)
            all_greeks = get_bulk_hist_all_greeks(symbol, nearest_past_expiration, start_date, end_date)[
                "response"]
            open_interest = get_bulk_hist_open_interest(symbol, nearest_past_expiration, start_date, end_date)[
                "response"]
            ohlc = get_bulk_hist_ohlc(symbol, nearest_past_expiration, start_date, end_date)["response"]
        except Exception as e:
            data_source = 3
            tb = traceback.extract_tb(e.__traceback__)
            filename, line_number, function_name, text = tb[-1]
            print(f"An error occurred: {e}")
            print(
                f"Error in file: {filename}, line number: {line_number}, function name: {function_name}, code line: {text}")
            last_trading_date = trading_date_list["response"][-2]
            start_date = last_trading_date
            end_date = last_trading_date
            # print(symbol, eastern_date_str, nearest_past_expiration, start_date, end_date, last_trading_date)
            all_greeks = get_bulk_hist_all_greeks(symbol, nearest_past_expiration, start_date, end_date)[
                "response"]
            open_interest = get_bulk_hist_open_interest(symbol, nearest_past_expiration, start_date, end_date)[
                "response"]
            ohlc = get_bulk_hist_ohlc(symbol, nearest_past_expiration, start_date, end_date)["response"]

    for ohlc_response in ohlc:
        contract = ohlc_response['contract']
        ticks = ohlc_response['ticks']
        right = contract['right']
        for tick in ticks:
            time_volume_dictionary[tick[0]][right] = time_volume_dictionary[tick[0]][right] + tick[5]

    for open_interest_response in open_interest:
        contract = open_interest_response['contract']
        ticks = open_interest_response['ticks'][-1]
        strike = contract['strike']
        right = contract['right']
        if strike not in stats:
            stats[strike] = {'C': {}, 'P': {}}
            latest_strike_list.append(strike)
        stats[strike][right]['open_interest'] = ticks[1]

    for greeks_response in all_greeks:
        contract = greeks_response['contract']
        ticks = greeks_response['ticks']
        strike = contract['strike']
        right = contract['right']
        open_interest = stats.get(strike, {}).get(right, {}).get('open_interest', 0)
        if strike not in stats:
            continue
        stats[strike][right]['gamma'] = [tick[9] for tick in ticks]
        stats[strike][right]['delta'] = [tick[3] for tick in ticks]
        stats[strike][right]['underlying_price'] = [tick[26] for tick in ticks]
        stats[strike][right]['ms_of_day'] = [tick[0] for tick in ticks]
        if right == 'C':
            stats[strike][right]['gamma2'] = [tick[9] * 100 * open_interest * tick[26] for tick in ticks]
            stats[strike][right]['delta2'] = [tick[3] * 100 * open_interest * tick[26] for tick in ticks]
        else:
            stats[strike][right]['gamma2'] = [tick[9] * (-100) * open_interest * tick[26] for tick in ticks]
            stats[strike][right]['delta2'] = [tick[3] * 100 * open_interest * tick[26] for tick in ticks]

    print("----------------------------------------------")
    price_list = []
    max_gamma_list = []
    min_gamma_list = []
    second_max_gamma_list = []
    second_min_gamma_list = []
    greek_times_list = []
    latest_support = [0, 0, 0, 0, 0]

    for i in range(time_start, time_end + 1, time_step):
        time_list.append(i)
        time_call_volume_list.append(time_volume_dictionary[i]['C'])
        time_put_volume_list.append(time_volume_dictionary[i]['P'])

    sorted_greeks_stats = sorted(stats.items(), key=lambda x: x[0])
    for strike, rights in sorted_greeks_stats:
        for right, values in rights.items():
            if right == 'C' and 'gamma2' in values:
                call_strike_list.append(strike)
                call_gamma_list.append(values['gamma2'])
                call_delta_list.append(values['delta2'])
            elif right == 'P' and 'gamma2' in values:
                put_strike_list.append(strike)
                put_gamma_list.append(values['gamma2'])
                put_delta_list.append(values['delta2'])
            greek_times_list = values['ms_of_day']
            price_list = values['underlying_price']

    latest_time_index = 0
    for i in range(len(time_list)):
        if time_list[i] not in greek_times_list:
            max_gamma_list.append(0)
            min_gamma_list.append(0)
            second_max_gamma_list.append(0)
            second_min_gamma_list.append(0)
            price_list.append(0)
        else:
            if data_source == 1:
                if milliseconds_since_midnight >= time_list[i]:
                    latest_time_index = i
                    # For Call Gamma
                    first_max_gamma_value = float('-inf')
                    second_max_gamma_value = float('-inf')
                    first_max_gamma_index = None
                    second_max_gamma_index = None

                    # For Put Gamma
                    first_min_gamma_value = float('inf')
                    second_min_gamma_value = float('inf')
                    first_min_gamma_index = None
                    second_min_gamma_index = None

                    for j in range(len(call_gamma_list)):
                        net_gamma = call_gamma_list[j][i]+put_gamma_list[j][i]
                        if net_gamma > first_max_gamma_value:
                            second_max_gamma_value, second_max_gamma_index = first_max_gamma_value, first_max_gamma_index
                            first_max_gamma_value, first_max_gamma_index = net_gamma, j
                        elif net_gamma > second_max_gamma_value:
                            second_max_gamma_value, second_max_gamma_index = net_gamma, j

                        if net_gamma < first_min_gamma_value:
                            second_min_gamma_value, second_min_gamma_index = first_min_gamma_value, first_min_gamma_index
                            first_min_gamma_value, first_min_gamma_index = net_gamma, j
                        elif net_gamma < second_min_gamma_value:
                            second_min_gamma_value, second_min_gamma_index = net_gamma, j

                    max_gamma_list.append(call_strike_list[first_max_gamma_index])
                    min_gamma_list.append(put_strike_list[first_min_gamma_index])
                    second_max_gamma_list.append(call_strike_list[second_max_gamma_index])
                    second_min_gamma_list.append(put_strike_list[second_min_gamma_index])
                    latest_support = [eastern_time.strftime('%Y-%m-%d %H:%M:%S %Z%z'), call_strike_list[first_max_gamma_index], put_strike_list[first_min_gamma_index], call_strike_list[second_max_gamma_index], put_strike_list[second_min_gamma_index]]
                else:
                    max_gamma_list.append(0)
                    min_gamma_list.append(0)
                    second_max_gamma_list.append(0)
                    second_min_gamma_list.append(0)
            else:
                first_max_gamma_value = float('-inf')
                second_max_gamma_value = float('-inf')
                first_max_gamma_index = None
                second_max_gamma_index = None

                # For Put Gamma
                first_min_gamma_value = float('inf')
                second_min_gamma_value = float('inf')
                first_min_gamma_index = None
                second_min_gamma_index = None

                latest_time_index = len(call_gamma_list[0])-1
                for j in range(len(call_gamma_list)):
                    net_gamma = call_gamma_list[j][i] + put_gamma_list[j][i]
                    if net_gamma > first_max_gamma_value:
                        second_max_gamma_value, second_max_gamma_index = first_max_gamma_value, first_max_gamma_index
                        first_max_gamma_value, first_max_gamma_index = net_gamma, j
                        # print(net_gamma, j)
                    elif net_gamma > second_max_gamma_value:
                        second_max_gamma_value, second_max_gamma_index = net_gamma, j


                    if net_gamma < first_min_gamma_value:
                        second_min_gamma_value, second_min_gamma_index = first_min_gamma_value, first_min_gamma_index
                        first_min_gamma_value, first_min_gamma_index = net_gamma, j
                        # print(net_gamma, j)
                    elif net_gamma < second_min_gamma_value:
                        second_min_gamma_value, second_min_gamma_index = net_gamma, j

                max_gamma_list.append(call_strike_list[first_max_gamma_index])
                min_gamma_list.append(put_strike_list[first_min_gamma_index])
                second_max_gamma_list.append(call_strike_list[second_max_gamma_index])
                second_min_gamma_list.append(put_strike_list[second_min_gamma_index])
                latest_support = [eastern_time.strftime('%Y-%m-%d %H:%M:%S %Z%z'), call_strike_list[first_max_gamma_index], put_strike_list[first_min_gamma_index],
                                call_strike_list[second_max_gamma_index], put_strike_list[second_min_gamma_index]]


    current_call_gamma_list = []
    current_put_gamma_list = []
    current_call_delta_list = []
    current_put_delta_list = []
    for j in range(len(call_gamma_list)):
        current_call_gamma_list.append(call_gamma_list[j][latest_time_index])
        current_call_delta_list.append(call_delta_list[j][latest_time_index])
    for j in range(len(put_gamma_list)):
        current_put_gamma_list.append(put_gamma_list[j][latest_time_index])
        current_put_delta_list.append(put_delta_list[j][latest_time_index])
    price_list = price_list[:len(time_list)]
    return time_list, time_call_volume_list, time_put_volume_list, latest_strike_list, call_latest_volume_list, \
        put_latest_volume_list, max_gamma_list, min_gamma_list, second_max_gamma_list, second_min_gamma_list, \
        price_list, latest_support, data_source, milliseconds_since_midnight, put_strike_list, current_call_gamma_list, current_put_gamma_list, current_call_delta_list,current_put_delta_list


def plt1(symbol, times_list, call_volume_list, put_volume_list):
    times_new_list = [time/60000 for time in times_list]
    times_list = times_new_list
    labels = [str(int(time//60))+":"+str(int(time%60)) for time in times_list]
    put_volume_new_list = [volume*(-1) for volume in put_volume_list]
    put_volume_list = put_volume_new_list
    total_call_put_width = 0.5  # 绿色和红色柱子的总宽度

    # 创建图表
    fig, ax = plt.subplots(figsize=(12.8, 4.8), facecolor='#101216')
    ax.set_facecolor('#101216')
    # 设置 x 轴的刻度位置和对应的标签
    display_labels = [""] * len(labels)
    for i in range(0, len(labels), 60):
        display_labels[i] = labels[i]
    plt.xticks(times_list, display_labels)
    # 隐藏四周的边框（即spines）
    for spine in ['top', 'bottom', 'left', 'right']:
        ax.spines[spine].set_visible(False)

    # 如果需要，可以显示网格线以帮助阅读图表
    ax.grid(axis='y', linestyle='--', linewidth=0.5, alpha=0.5)

    # 绘制call_gamma的柱子
    ax.bar(times_list, call_volume_list, width=total_call_put_width, color='#00eb00', label='Call Volume')

    # 绘制put_gamma的柱子
    ax.bar(times_list, put_volume_list, width=total_call_put_width, color='#e8e8e8', label='Put Volume', bottom=0)

    # 设置图表标题和坐标轴标签
    # ax.set_title('Gamma Values for Call and Put Options', color='white')
    ax.set_xlabel('Time', color='white', fontsize=24)
    ax.set_ylabel('', color='white')

    # 设置坐标轴刻度颜色
    ax.tick_params(axis='x', colors='white', labelsize=24)
    ax.tick_params(axis='y', colors='white', labelsize=24)
    max_abs = max(max(call_volume_list), abs(min(put_volume_list)))
    plt.ylim(-max_abs, max_abs)
    plt.subplots_adjust(left=0.1, right=0.95, top=0.99, bottom=0.2)
    plt.savefig('./images/' + symbol + '-live-volume' + '.png')
    plt.close()

def plt2(symbol, times_list, max_gamma_list, min_gamma_list, second_max_gamma_list, second_min_gamma_list,
         price_list, data_source, milliseconds_since_midnight):
    # Convert times_list to minutes
    times_new_list = [time / 60000 for time in times_list]
    # Use the modified times list
    times_list = times_new_list
    # Define x_starts and x_ends based on the modified times list
    x_starts = times_list
    x_ends = [x + 1 for x in times_list]

    # Create a new figure and axes
    fig, ax = plt.subplots(figsize=(12.8, 9.6), facecolor='#101216')
    ax.set_facecolor('#101216')

    # Hide the spines
    for spine in ['top', 'bottom', 'left', 'right']:
        ax.spines[spine].set_visible(False)
    ax.set_xticks([])

    red_color = '#800000'
    bright_red_color = '#FF6666'
    green_color = '#006600'
    bright_green_color = '#99FF99'
    white_color = 'white'

    max_gamma_list = [value / 1000 for value in max_gamma_list]
    min_gamma_list = [value / 1000 for value in min_gamma_list]
    second_max_gamma_list = [value / 1000 for value in second_max_gamma_list]
    second_min_gamma_list = [value / 1000 for value in second_min_gamma_list]

    # Plot the lines
    time_index = 0
    milliseconds_since_midnight = milliseconds_since_midnight / 60000
    for i in range(len(times_list)):
        if times_list[i] < milliseconds_since_midnight:
            time_index += 1
        else:
            break
    if data_source == 1:
        ax.plot(times_list[:time_index], price_list[:time_index], color=white_color)
    else:
        ax.plot(times_list, price_list, color=white_color)

    # 为 max_gamma_list 创建散点
    for y, start, end in zip(max_gamma_list, x_starts, x_ends):
        # 创建从 start 到 end（不包括 end）的整数列表
        x_points = list(range(int(start), int(end)))
        # 如果 start 不是一个整数，确保它也被包含
        if start % 1 != 0:
            x_points.insert(0, int(start))
        # 绘制散点
        ax.scatter(x_points, [y] * len(x_points), color=red_color, s=2)

    # 为 min_gamma_list 创建散点
    for y, start, end in zip(min_gamma_list, x_starts, x_ends):
        x_points = list(range(int(start), int(end)))
        if start % 1 != 0:
            x_points.insert(0, int(start))
        ax.scatter(x_points, [y] * len(x_points), color=green_color, s=2)

    # 为 second_max_gamma_list 创建散点
    for y, start, end in zip(second_max_gamma_list, x_starts, x_ends):
        x_points = list(range(int(start), int(end)))
        if start % 1 != 0:
            x_points.insert(0, int(start))
        ax.scatter(x_points, [y] * len(x_points), color=bright_red_color, s=2)

    # 为 second_min_gamma_list 创建散点
    for y, start, end in zip(second_min_gamma_list, x_starts, x_ends):
        x_points = list(range(int(start), int(end)))
        if start % 1 != 0:
            x_points.insert(0, int(start))
        ax.scatter(x_points, [y] * len(x_points), color=bright_green_color, s=2)

    y_value_list = []
    y_value_list.extend(max_gamma_list)
    y_value_list.extend(min_gamma_list)
    y_value_list.extend(price_list)
    # y_value_list.extend(second_max_gamma_list)
    # y_value_list.extend(second_min_gamma_list)
    ax.set_xlim(min(x_starts), max(x_ends))
    non_zero_y_values = [value for value in y_value_list if value != 0]
    sorted_y_value_list = sorted(non_zero_y_values)
    y_min_index = int(0.05 * len(sorted_y_value_list))
    y_max_index = int(0.95 * len(sorted_y_value_list))
    y_min = sorted_y_value_list[y_min_index]
    y_max = sorted_y_value_list[y_max_index]
    if max(price_list) > y_max:
        y_max = max(price_list)
    if min(price_list) < y_min:
        y_min = min(price_list)

    ylim = (y_max + y_min) * 0.003
    ax.set_ylim(y_min - ylim, y_max + ylim)
    ax.tick_params(axis='y', colors='white')
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0.1, right=0.95, top=0.9, bottom=0.1)
    plt.savefig(f'./images/{symbol}-live-gamma.png')
    plt.close()
    return y_min - ylim, y_max + ylim


def plt3(symbol, strikes, call_values, put_values, ymin, ymax):
    strikes = [strike/1000 for strike in strikes]
    put_values = [put_value * (-1) for put_value in put_values]
    min_diff = abs(strikes[1] - strikes[0])
    for i in range(1, len(strikes) - 1):
        current_diff = abs(strikes[i + 1] - strikes[i])
        if current_diff < min_diff:
            min_diff = current_diff
    total_call_put_width = min_diff * 0.8

    fig, ax = plt.subplots(figsize=(4.8, 9.6), facecolor='#101216')
    ax.set_facecolor('#101216')
    ax.set_xlabel('', color='white')
    ax.set_ylabel('', color='white')
    # 设置坐标轴刻度颜色
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    # 隐藏四周的边框
    for spine in ['top', 'bottom', 'left', 'right']:
        ax.spines[spine].set_visible(False)
    # 绘制call_gamma的柱子
    ax.barh(numpy.array(strikes).astype(float) + total_call_put_width/6, call_values, color='#800000', label='Call Gamma', height=total_call_put_width/3)
    ax.barh(numpy.array(strikes).astype(float) - total_call_put_width/6, put_values, color='#006600', label='Put Gamma', height=total_call_put_width/3)

    # 显示图表
    # 调整x轴的显示范围，去除前半部分没有数据的部分
    max_abs = max(max(call_values), abs(min(put_values)))
    plt.xlim(0, max_abs)
    plt.ylim(ymin, ymax)
    ax.xaxis.set_visible(False)
    ax.set_xlim(0, max_abs)

    # 获取当前 y 轴的刻度
    default_ticks = ax.get_yticks()

    # 计算并插入中值
    new_ticks = []
    for i in range(len(default_ticks) - 1):
        # 添加当前刻度
        new_ticks.append(default_ticks[i])
        # 计算并添加中值
        mid_value = (default_ticks[i] + default_ticks[i + 1]) / 2.0
        new_ticks.append(mid_value)

    # 添加最后一个刻度
    new_ticks.append(default_ticks[-1])
    for tick_index in range(len(new_ticks)):
        tick_value = new_ticks[tick_index]
        if abs(tick_value - round(tick_value)) < 0.1:
            new_ticks[tick_index] = int(tick_value)
    # 设置新的 y 轴刻度
    ax.set_yticks(new_ticks)
    ax.set_yticklabels(ax.get_yticks(), fontsize=24)  # 可以根据需要调整字体大小
    plt.ylim(ymin, ymax)
    plt.subplots_adjust(left=0.25, right=0.99, top=0.9, bottom=0.1)
    plt.savefig(f'./images/{symbol}-current-gamma.png')
    plt.close()

def plt4(symbol, strikes, call_values, put_values, ymin, ymax):
    strikes = [strike/1000 for strike in strikes]
    put_values = [put_value * (-1) for put_value in put_values]
    min_diff = abs(strikes[1] - strikes[0])
    for i in range(1, len(strikes) - 1):
        current_diff = abs(strikes[i + 1] - strikes[i])
        if current_diff < min_diff:
            min_diff = current_diff
    total_call_put_width = min_diff * 0.8

    fig, ax = plt.subplots(figsize=(4.8, 9.6), facecolor='#101216')
    ax.set_facecolor('#101216')
    ax.set_xlabel('', color='white')
    ax.set_ylabel('', color='white')
    # 设置坐标轴刻度颜色
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    # 隐藏四周的边框
    for spine in ['top', 'bottom', 'left', 'right']:
        ax.spines[spine].set_visible(False)
    # 绘制call_gamma的柱子
    ax.barh(numpy.array(strikes).astype(float) + total_call_put_width / 6, call_values, color='#800000',
            label='Call Gamma', height=total_call_put_width / 3)
    ax.barh(numpy.array(strikes).astype(float) - total_call_put_width / 6, put_values, color='#006600',
            label='Put Gamma', height=total_call_put_width / 3)

    # 显示图表
    # 调整x轴的显示范围，去除前半部分没有数据的部分
    max_abs = max(max(call_values), abs(min(put_values)))
    plt.xlim(0, max_abs)
    plt.ylim(ymin, ymax)
    ax.xaxis.set_visible(False)
    ax.invert_xaxis()
    ax.yaxis.tick_right()
    ax.yaxis.set_label_position("right")

    # 获取当前 y 轴的刻度
    default_ticks = ax.get_yticks()

    # 计算并插入中值
    new_ticks = []
    for i in range(len(default_ticks) - 1):
        # 添加当前刻度
        new_ticks.append(default_ticks[i])
        # 计算并添加中值
        mid_value = (default_ticks[i] + default_ticks[i + 1]) / 2.0
        new_ticks.append(mid_value)
    # 添加最后一个刻度
    new_ticks.append(default_ticks[-1])
    for tick_index in range(len(new_ticks)):
        tick_value = new_ticks[tick_index]
        if abs(tick_value - round(tick_value)) < 0.1:
            new_ticks[tick_index] = int(tick_value)
    # 设置新的 y 轴刻度
    ax.set_yticks(new_ticks)
    ax.set_yticklabels(ax.get_yticks(), fontsize=24)  # 可以根据需要调整字体大小
    plt.ylim(ymin, ymax)
    plt.subplots_adjust(left=0.01, right=0.75, top=0.9, bottom=0.1)
    plt.savefig(f'./images/{symbol}-current-delta.png')
    plt.close()

def save_plot(symbol):
    time_list, time_call_volume_list, time_put_volume_list, latest_strike_list, call_latest_volume_list, \
        put_latest_volume_list, max_gamma_list, min_gamma_list, second_max_gamma_list, second_min_gamma_list, \
        price_list, latest_support, data_source, milliseconds_since_midnight, strike_list, current_call_gamma_list, current_put_gamma_list, current_call_delta_list,current_put_delta_list = get_live_plt_data(symbol)

    plt1(symbol, time_list, time_call_volume_list, time_put_volume_list)
    ymin, ymax = plt2(symbol, time_list, max_gamma_list, min_gamma_list, second_max_gamma_list, second_min_gamma_list,
                      price_list, data_source, milliseconds_since_midnight)

    plt3(symbol, strike_list, current_call_gamma_list, current_put_gamma_list, ymin, ymax)
    plt4(symbol, strike_list, current_call_delta_list, current_put_delta_list, ymin, ymax)

    img1 = Image.open('./images/' + symbol + '-live-gamma' + '.png')
    img2 = Image.open('./images/' + symbol + '-live-volume.png')
    img3 = Image.open('./images/' + symbol + '-current-gamma' + '.png')
    img4 = Image.open('./images/' + symbol + '-current-delta' + '.png')

    # 获取图像尺寸
    width1, height1 = img1.size
    width2, height2 = img2.size
    width3, height3 = img3.size
    width4, height4 = img4.size
    # 创建新的空白图像来容纳所有图像
    new_width = width3 + width1 + width4
    new_img = Image.new('RGB', (new_width, height1 + height2), "#101216")

    # 粘贴图像
    offset = 0
    new_img.paste(img3, (offset, 0))
    offset += width3
    new_img.paste(img1, (offset, 0))
    offset += width1
    new_img.paste(img4, (offset, 0))

    offset = 0
    new_img.paste(img2, (width3, height1))

    # 添加Logo水印
    logo = Image.open('logo.png').convert("RGBA")
    logo = logo.resize((600, 600), Image.LANCZOS)
    logo = adjust_transparency(logo, 0.2)

    # 计算Logo位置
    position = ((new_img.width - logo.width) // 2, (new_img.height - logo.height) // 2)
    new_img.paste(logo, position, mask=logo)
    # 保存新的图像
    new_img.save('./images/' + symbol + '-live' + '.png')
    return latest_support, data_source


def get_latest_plot(symbol):
    # 获取当前时间
    eastern_time = get_america_eastern_time()  # 假设这个函数已经定义好了
    eastern_date = eastern_time.date().strftime('%Y%m%d')
    start_time = datetime.now()

    # 打开图片
    symbol_latest_support, data_source = save_plot(symbol)  # 假设这个函数已经定义好了
    img = Image.open(f'./images/{symbol}-live.png')
    img.save(f'./images/{symbol}.png')

    return symbol_latest_support, data_source


def generate_words(symbol_latest_support, symbol):
    # 获取当前的东部时间
    content = ""
    content += f"Ticker: {symbol}\n"
    content += f"Date & Time: {symbol_latest_support[0]}\n\n"

    # 添加支撑点信息
    content += f"Strongest - Magnet/Rejection: {str(int(symbol_latest_support[1])/1000)}\n"
    content += f"-Magnet/Rejection: {str(int(symbol_latest_support[3])/1000)}\n\n"

    # 添加支撑点信息
    content += f"Strongest + Magnet/Rejection: {str(int(symbol_latest_support[2])/1000)}\n"
    content += f"+ Magnet/Rejection: {str(int(symbol_latest_support[4])/1000)}\n\n"
    return content


# 辅助函数用来调整图像的透明度
def adjust_transparency(image, opacity):
    assert opacity >= 0 and opacity <= 1
    image = image.convert("RGBA")
    alpha = image.split()[3]
    alpha = ImageEnhance.Brightness(alpha).enhance(opacity)
    image.putalpha(alpha)
    return image


if __name__ == "__main__":
    # symbol1="spxw"
    # symbol2="spy"
    # time_list, time_call_volume_list, time_put_volume_list, latest_strike_list, call_latest_volume_list, \
    #     put_latest_volume_list, max_gamma_list, min_gamma_list, second_max_gamma_list, second_min_gamma_list, \
    #     price_list, latest_support, data_source, milliseconds_since_midnight, strike_list, current_call_gamma_list, current_put_gamma_list, current_call_delta_list,current_put_delta_list = get_live_plt_data(symbol1)
    # plt1(symbol1, time_list, time_call_volume_list, time_put_volume_list)
    #
    # ymin, ymax = plt2(symbol1, time_list, max_gamma_list, min_gamma_list, second_max_gamma_list, second_min_gamma_list, price_list, data_source, milliseconds_since_midnight)
    #
    # plt3(symbol1, strike_list, current_call_gamma_list, current_put_gamma_list, ymin, ymax)
    # plt4(symbol1, strike_list, current_call_delta_list, current_put_delta_list, ymin, ymax)
    #
    # img1 = Image.open('./images/' + symbol1 + '-live-gamma' + '.png')
    # img2 = Image.open(f'./images/{symbol1}-live-volume.png')
    # img3 = Image.open('./images/' + symbol1 + '-current-gamma' + '.png')
    # img4 = Image.open('./images/' + symbol1 + '-current-delta' + '.png')
    #
    # # # 计算最大高度
    # # max_height = max(img1.height, img3.height)
    # #
    # # # 图片重采样，确保高度一致
    # # img1_resized = img1.resize((int(img1.width * max_height / img1.height), max_height), Image.LANCZOS)
    # # img3_resized = img3.resize((int(img3.width * max_height / img3.height), max_height), Image.LANCZOS)
    # #
    # # # 拼接图片
    # # total_width = img1_resized.width + img3_resized.width
    # # new_img = Image.new('RGB', (total_width, max_height))
    # #
    # # # 粘贴图片
    # # new_img.paste(img1_resized, (0, 0))
    # # new_img.paste(img3_resized, (img1_resized.width, 0))
    # # new_img.show()
    # #
    # # # 调整 img2 的宽度与 img1_resized 的宽度一致
    # # img2_resized = img2.resize((img1_resized.width, int(img2.height * img1_resized.width / img2.width)), Image.LANCZOS)
    # #
    # # # 创建最终的图片
    # # final_height = new_img.height + img2_resized.height
    # # final_img = Image.new('RGB', (total_width, final_height))
    # #
    # # # 粘贴 img1 和 img3 的组合图片
    # # final_img.paste(new_img, (0, 0))
    # #
    # # # 在左下角粘贴 img2
    # # final_img.paste(img2_resized, (0, new_img.height))
    # #
    # # # 保存最终结果
    # # final_img.save('./images/' + symbol1 + '-final-combined.png')
    # # 获取图像尺寸
    # width1, height1 = img1.size
    # width2, height2 = img2.size
    # width3, height3 = img3.size
    # width4, height4 = img4.size
    #
    # # 假设所有图像都需要统一高度到最大高度
    # # max_height = max(height1, height2, height3, height4)
    # #
    # # # 按照最大高度调整其他图像的高度，并保持宽度比例
    # # if height1 != max_height:
    # #     width1 = int((max_height / height1) * width1)
    # #     img1 = img1.resize((width1, max_height))
    # #
    # # if height2 != max_height:
    # #     width2 = int((max_height / height2) * width2)
    # #     img2 = img2.resize((width2, max_height))
    # #
    # # if height3 != max_height:
    # #     width3 = int((max_height / height3) * width3)
    # #     img3 = img3.resize((width3, max_height))
    # #
    # # if height4 != max_height:
    # #     width4 = int((max_height / height4) * width4)
    # #     img4 = img4.resize((width4, max_height))
    #
    # # 创建新的空白图像来容纳所有图像
    # new_width = width3 + width1 + width4
    # new_img = Image.new('RGB', (new_width, height1 + height2), "#101216")
    #
    # # 粘贴图像
    # offset = 0
    # new_img.paste(img3, (offset, 0))
    # offset += width3
    # new_img.paste(img1, (offset, 0))
    # offset += width1
    # new_img.paste(img4, (offset, 0))
    #
    # offset = 0
    # new_img.paste(img2, (width3, height1))
    #
    # # 添加Logo水印
    # logo = Image.open('logo.png').convert("RGBA")
    # logo = logo.resize((600, 600), Image.LANCZOS)
    # logo = adjust_transparency(logo, 0.2)
    #
    # # 计算Logo位置
    # position = ((new_img.width - logo.width) // 2, (new_img.height - logo.height) // 2)
    # new_img.paste(logo, position, mask=logo)
    #
    # # 保存新图像
    # new_img.save(f"./images/{symbol1}-combined.png")
    symbol = "spxw"
    try:
        symbol_latest_support, data_source = get_latest_plot(symbol)
        content = generate_words(symbol_latest_support, symbol)
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        filename, line_number, function_name, text = tb[-1]
        print(f"An error occurred: {e}")
        print(
            f"Error in file: {filename}, line number: {line_number}, function name: {function_name}, code line: {text}")
    # 等待60秒