from flask import Flask, jsonify, render_template, request
import sqlite3
from datetime import datetime, timedelta, date
import numpy
import pandas as pd
import json

app = Flask(__name__)

@app.route("/")
def index():
    last_7_days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(6, -1, -1)]
    
    last_7_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]
    
    active_users = [0] * 7
    
    new_users = [0] * 7

    con = sqlite3.connect("database.db")
    
    cur = con.cursor()

    # Active users
    cur.execute('SELECT user_id, login_date FROM user_activity WHERE login_date BETWEEN ? AND ?', (last_7_dates[0], last_7_dates[-1]))
    
    rows = cur.fetchall()
    
    data = pd.DataFrame(rows, columns=["user_id", "login_date"])
    
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)
    
    for i, date in enumerate(last_7_dates):
        active_users[i] = sum(data["login_date"] == date)

    # New users
    cur.execute('SELECT id, created_at FROM users WHERE created_at BETWEEN ? AND ?', (last_7_dates[0], last_7_dates[-1]))
    
    rows = cur.fetchall()
    
    data = pd.DataFrame(rows, columns=["id", "created_at"])
    
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)
    
    for i, date in enumerate(last_7_dates):
        new_users[i] = sum(data["created_at"] == date)


    con.close()
    return render_template("index.html", last_7_days=last_7_days, active_users=active_users, new_users=new_users)





@app.route("/overview")
def overview():

    # get last 7 days
    last_7_days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(6, -1, -1)]

    # get last 7 dates
    last_7_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]

    # 7 dates from 7 days ago
    dates_from_7_days_ago = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(13, 6, -1)]

    # get last 30 dates
    last_30_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(29, -1, -1)]

    # get last 30 days
    last_30_days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(29, -1, -1)]

    # 30 dates from 30 days ago
    dates_from_30_days_ago = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(59, 29, -1)]

    # get last 60 dates
    last_60_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(59, -1, -1)]

    # get last 60 days
    last_60_days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(59, -1, -1)]

    # 60 dates from 60 days ago
    dates_ending_60_days_ago = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(119, 59, -1)]

    # connect to database
    con = sqlite3.connect("database.db")

    # cursor
    cur = con.cursor()

    # cur.execute('DELETE FROM user_location')

    # cur.execute("""INSERT INTO user_location (user_id, latitude, longitude, street_address) VALUES (5066, 37.958627, 23.727178, 'Solonos 90, 11410 Athens, Greece'), (5067, 37.030187, 22.122233, 'Faron 72, 24110 Kalamata, Greece'), (5068, 38.225352, 21.719503, 'Korinthou 104, 26228 Patras, Greece'), (5069, 37.961746, 23.687907, 'Solonos 32, 11612 Athens, Greece'), (5070, 37.984362, 23.706634, 'Kifisias 90, 11687 Athens, Greece'), (5071, 37.998923, 23.743764, 'Patision 3, 11814 Athens, Greece'), (5072, 40.660345, 22.980717, 'Aristotelous 33, 54630 Thessaloniki, Greece'), (5073, 40.677531, 22.951984, 'Mitropoleos 92, 54639 Thessaloniki, Greece'), (5074, 37.979952, 23.745302, 'Patision 77, 10694 Athens, Greece'), (5075, 38.001891, 23.699245, 'Panepistimiou 62, 10734 Athens, Greece'), (5076, 37.986013, 23.724728, 'Adrianou 59, 11767 Athens, Greece'), (5077, 37.027238, 22.101308, 'Aristomenous 48, 24124 Kalamata, Greece'), (5078, 41.149487, 24.884476, '28is Oktovriou 96, 67127 Xanthi, Greece'), (5079, 37.511244, 22.389756, 'Ethnikis Antistaseos 123, 22107 Tripoli, Greece'), (5080, 35.348259, 25.158762, 'Dikaiosynis 87, 71387 Heraklion, Greece'), (5081, 38.265305, 21.737549, 'Korinthou 56, 26309 Patras, Greece'), (5082, 41.133569, 24.885198, 'Megalou Alexandrou 126, 67114 Xanthi, Greece'), (5083, 35.332213, 25.131103, 'Chortatson 61, 71289 Heraklion, Greece'), (5084, 37.973870, 23.761820, 'Ermou 112, 11018 Athens, Greece'), (5085, 37.961801, 23.706073, 'Solonos 1, 11500 Athens, Greece'), (5086, 38.257551, 21.716823, 'Korinthou 94, 26242 Patras, Greece'), (5087, 37.991435, 23.746575, 'Aiolou 27, 10711 Athens, Greece'), (5088, 37.986145, 23.687788, 'Ermou 27, 10693 Athens, Greece'), (5089, 37.921984, 23.657920, 'Karaiskou 49, 18541 Piraeus, Greece'), (5090, 40.612656, 22.975501, 'Vasilissis Olgas 15, 54654 Thessaloniki, Greece'), (5091, 38.024067, 23.724398, 'Vouliagmenis 28, 11468 Athens, Greece'), (5092, 37.976360, 23.723745, 'Ermou 109, 11803 Athens, Greece'), (5093, 37.997025, 23.696465, 'Aiolou 3, 11769 Athens, Greece'), (5094, 38.013238, 23.699747, 'Kifisias 10, 10881 Athens, Greece'), (5095, 38.007713, 23.759767, 'Stadiou 148, 10477 Athens, Greece'), (5096, 39.363900, 22.942589, 'Iasonos 111, 38370 Volos, Greece'), (5097, 40.643140, 22.973134, 'Tsimiski 133, 54632 Thessaloniki, Greece'), (5098, 37.931314, 23.644252, 'Karaiskou 82, 18538 Piraeus, Greece'), (5099, 37.044792, 22.096914, 'Navarinou 57, 24116 Kalamata, Greece'), (5100, 37.989440, 23.684956, 'Adrianou 8, 11132 Athens, Greece'), (5101, 40.632336, 22.972466, 'Aristotelous 82, 54627 Thessaloniki, Greece'), (5102, 38.011033, 23.727224, 'Ermou 27, 11179 Athens, Greece'), (5103, 35.357788, 25.123304, 'Kalokairinou 15, 71366 Heraklion, Greece'), (5104, 40.654302, 22.920490, 'Vasilissis Olgas 77, 54647 Thessaloniki, Greece'), (5105, 37.944416, 23.721509, 'Aiolou 19, 11806 Athens, Greece'), (5106, 38.015280, 23.724860, 'Stadiou 58, 11106 Athens, Greece'), (5107, 35.342203, 25.130346, 'Chortatson 122, 71208 Heraklion, Greece'), (5108, 38.255383, 21.754164, 'Maizonos 118, 26278 Patras, Greece'), (5109, 38.026286, 23.730075, 'Patision 65, 11511 Athens, Greece'), (5110, 35.341086, 25.151347, 'Evans 51, 71279 Heraklion, Greece'), (5111, 38.241794, 21.714904, 'Gounari 47, 26275 Patras, Greece'), (5112, 35.325851, 25.136088, '1821 71, 71385 Heraklion, Greece'), (5113, 37.937589, 23.622330, 'Karaiskou 82, 18547 Piraeus, Greece'), (5114, 37.979778, 23.731897, 'Stadiou 98, 11657 Athens, Greece'), (5115, 38.025368, 23.706623, 'Stadiou 115, 10706 Athens, Greece'), (5116, 40.613734, 22.913316, 'Aristotelous 51, 54648 Thessaloniki, Greece'), (5117, 37.992694, 23.699219, 'Adrianou 22, 10728 Athens, Greece'), (5118, 37.922273, 23.640352, 'Tsamadou 124, 18544 Piraeus, Greece'), (5119, 37.942236, 23.688698, 'Ermou 112, 11722 Athens, Greece'), (5120, 37.942497, 23.744094, 'Solonos 32, 11270 Athens, Greece'), (5121, 38.232714, 21.716051, 'Maizonos 39, 26401 Patras, Greece'), (5122, 37.960550, 23.668890, 'Karaiskou 95, 18531 Piraeus, Greece'), (5123, 38.024810, 23.731210, 'Vouliagmenis 74, 11582 Athens, Greece'), (5124, 37.032780, 22.119204, 'Aristomenous 61, 24110 Kalamata, Greece'), (5125, 37.959624, 23.703506, 'Stadiou 102, 11300 Athens, Greece'), (5126, 40.653423, 22.922786, 'Vasilissis Olgas 81, 54645 Thessaloniki, Greece'), (5127, 37.985868, 23.734465, 'Solonos 6, 11730 Athens, Greece'), (5128, 35.344248, 25.119210, 'Kalokairinou 75, 71223 Heraklion, Greece'), (5129, 38.006768, 23.696081, 'Ermou 129, 11379 Athens, Greece'), (5130, 35.338359, 25.158337, 'Kalokairinou 119, 71403 Heraklion, Greece'), (5131, 37.979042, 23.745783, 'Vouliagmenis 86, 10573 Athens, Greece'), (5132, 37.998730, 23.747485, 'Aiolou 94, 11460 Athens, Greece'), (5133, 37.959259, 23.758889, 'Vouliagmenis 95, 10506 Athens, Greece'), (5134, 35.322897, 25.121916, 'Dikaiosynis 116, 71282 Heraklion, Greece'), (5135, 38.028317, 23.765778, 'Solonos 46, 11298 Athens, Greece'), (5136, 40.650401, 22.949566, 'Vasilissis Olgas 136, 54634 Thessaloniki, Greece'), (5137, 38.027428, 23.731926, 'Syngrou 118, 11691 Athens, Greece'), (5138, 37.953467, 23.663944, 'Akti Miaouli 18, 18534 Piraeus, Greece'), (5139, 40.642678, 22.932317, 'Mitropoleos 83, 54647 Thessaloniki, Greece'), (5140, 38.024619, 23.695478, 'Aiolou 40, 10869 Athens, Greece'), (5141, 37.964565, 23.699166, 'Panepistimiou 84, 11501 Athens, Greece'), (5142, 39.380192, 22.930717, 'Iasonos 121, 38331 Volos, Greece'), (5143, 35.318390, 25.157650, 'Dikaiosynis 48, 71370 Heraklion, Greece'), (5144, 38.023217, 23.725146, 'Vouliagmenis 8, 11147 Athens, Greece'), (5145, 38.028511, 23.731061, 'Ermou 37, 11201 Athens, Greece'), (5146, 37.941140, 23.758474, 'Adrianou 4, 11165 Athens, Greece'), (5147, 37.926873, 23.630670, 'Iroon Polytechniou 52, 18536 Piraeus, Greece'), (5148, 37.940149, 23.668339, 'Tsamadou 72, 18547 Piraeus, Greece'), (5149, 35.331381, 25.145580, 'Evans 77, 71229 Heraklion, Greece'), (5150, 38.006078, 23.714679, 'Solonos 49, 11210 Athens, Greece'), (5151, 37.941955, 23.704948, 'Solonos 131, 11066 Athens, Greece'), (5152, 38.011639, 23.764060, 'Adrianou 38, 11484 Athens, Greece'), (5153, 38.005361, 23.757478, 'Panepistimiou 108, 11284 Athens, Greece'), (5154, 35.331981, 25.119381, '1821 98, 71315 Heraklion, Greece'), (5155, 40.610379, 22.977007, 'Aristotelous 84, 54646 Thessaloniki, Greece'), (5156, 38.259055, 21.734692, 'Agios Nikolaos 97, 26476 Patras, Greece'), (5157, 37.946824, 23.718088, 'Ermou 109, 11674 Athens, Greece'), (5158, 38.019153, 23.715662, 'Stadiou 36, 11220 Athens, Greece'), (5159, 38.026546, 23.714837, 'Adrianou 110, 10510 Athens, Greece'), (5160, 37.517474, 22.379380, 'Kalamon 2, 22114 Tripoli, Greece'), (5161, 38.015360, 23.768945, 'Kifisias 98, 10943 Athens, Greece'), (5162, 40.644124, 22.904670, 'Mitropoleos 29, 54655 Thessaloniki, Greece'), (5163, 40.638696, 22.942506, 'Vasilissis Olgas 126, 54629 Thessaloniki, Greece'), (5164, 37.961792, 23.760623, 'Patision 112, 11033 Athens, Greece'), (5165, 37.938942, 23.769664, 'Patision 95, 11497 Athens, Greece'), (5166, 39.364668, 22.960354, 'Iasonos 135, 38388 Volos, Greece'), (5167, 37.960566, 23.721383, 'Solonos 131, 10655 Athens, Greece'), (5168, 37.934306, 23.633161, 'Sotiros Dios 125, 18538 Piraeus, Greece'), (5169, 39.363150, 22.960477, 'Ermou 99, 38370 Volos, Greece'), (5170, 37.989197, 23.722353, 'Panepistimiou 27, 11026 Athens, Greece'), (5171, 38.227568, 21.734120, 'Maizonos 138, 26275 Patras, Greece'), (5172, 38.233797, 21.749626, 'Ermou 28, 26401 Patras, Greece'), (5173, 37.958753, 23.714468, 'Syngrou 133, 10587 Athens, Greece'), (5174, 39.630070, 19.936285, 'Alexandras 104, 49108 Corfu, Greece'), (5175, 35.313839, 25.156383, 'Kalokairinou 5, 71380 Heraklion, Greece'), (5176, 40.622170, 22.953782, 'Agias Sofias 49, 54632 Thessaloniki, Greece'), (5177, 39.614277, 19.934915, 'Kapodistriou 72, 49126 Corfu, Greece'), (5178, 40.622163, 22.975218, 'Mitropoleos 24, 54635 Thessaloniki, Greece'), (5179, 39.361979, 22.959583, 'Ermou 120, 38225 Volos, Greece'), (5180, 41.131556, 24.896576, '28is Oktovriou 42, 67124 Xanthi, Greece'), (5181, 41.144107, 24.883909, 'Vasileos Konstantinou 50, 67131 Xanthi, Greece'), (5182, 38.013153, 23.770799, 'Vouliagmenis 27, 11569 Athens, Greece'), (5183, 35.318681, 25.153294, '1821 77, 71384 Heraklion, Greece'), (5184, 37.991975, 23.731425, 'Stadiou 17, 11039 Athens, Greece'), (5185, 37.944661, 23.739112, 'Panepistimiou 93, 10885 Athens, Greece'), (5186, 40.627649, 22.972626, 'Mitropoleos 105, 54628 Thessaloniki, Greece'), (5187, 37.951272, 23.685826, 'Patision 83, 11226 Athens, Greece'), (5188, 38.019677, 23.730039, 'Panepistimiou 69, 11839 Athens, Greece'), (5189, 40.600296, 22.974472, 'Mitropoleos 133, 54629 Thessaloniki, Greece'), (5190, 35.348017, 25.134473, 'Dikaiosynis 93, 71396 Heraklion, Greece'), (5191, 37.968848, 23.747664, 'Adrianou 39, 11379 Athens, Greece'), (5192, 38.004885, 23.766186, 'Panepistimiou 62, 10607 Athens, Greece'), (5193, 40.667624, 22.928212, 'Vasilissis Olgas 95, 54632 Thessaloniki, Greece'), (5194, 35.351353, 25.124456, '1821 144, 71373 Heraklion, Greece'), (5195, 40.615764, 22.973461, 'Vasilissis Olgas 40, 54648 Thessaloniki, Greece'), (5196, 40.667072, 22.962407, 'Vasilissis Olgas 102, 54634 Thessaloniki, Greece'), (5197, 40.618468, 22.977238, 'Mitropoleos 8, 54626 Thessaloniki, Greece'), (5198, 38.015947, 23.722906, 'Panepistimiou 56, 10570 Athens, Greece'), (5199, 41.123909, 24.879957, 'Megalou Alexandrou 97, 67102 Xanthi, Greece'), (5200, 40.643696, 22.923320, 'Agias Sofias 122, 54646 Thessaloniki, Greece'), (5201, 38.008454, 23.741149, 'Stadiou 85, 10921 Athens, Greece'), (5202, 37.956927, 23.738078, 'Solonos 12, 10900 Athens, Greece'), (5203, 40.679605, 22.926264, 'Agias Sofias 38, 54643 Thessaloniki, Greece'), (5204, 37.938195, 23.641803, 'Tsamadou 118, 18535 Piraeus, Greece'), (5205, 37.049362, 22.123614, 'Aristomenous 143, 24132 Kalamata, Greece'), (5206, 39.355134, 22.957024, 'Iasonos 76, 38383 Volos, Greece'), (5207, 37.020623, 22.124542, 'Navarinou 65, 24101 Kalamata, Greece'), (5208, 37.959886, 23.734332, 'Kifisias 53, 10669 Athens, Greece'), (5209, 37.960267, 23.740789, 'Solonos 82, 10799 Athens, Greece'), (5210, 40.668099, 22.936105, 'Agias Sofias 59, 54629 Thessaloniki, Greece'), (5211, 37.948852, 23.646987, 'Filonos 117, 18540 Piraeus, Greece'), (5212, 38.000573, 23.715110, 'Patision 147, 11576 Athens, Greece'), (5213, 39.615108, 19.937478, 'Kapodistriou 63, 49125 Corfu, Greece'), (5214, 35.354519, 25.165116, 'Kalokairinou 16, 71322 Heraklion, Greece'), (5215, 37.968335, 23.750525, 'Aiolou 26, 10795 Athens, Greece'), (5216, 37.517450, 22.394202, 'Ethnikis Antistaseos 30, 22117 Tripoli, Greece'), (5217, 38.019909, 23.703566, 'Vouliagmenis 91, 11701 Athens, Greece'), (5218, 37.923182, 23.653553, 'Iroon Polytechniou 123, 18534 Piraeus, Greece'), (5219, 40.631106, 22.958860, 'Mitropoleos 99, 54627 Thessaloniki, Greece'), (5220, 38.004600, 23.684646, 'Solonos 95, 10509 Athens, Greece'), (5221, 37.988918, 23.718797, 'Kifisias 106, 11215 Athens, Greece'), (5222, 38.001474, 23.762069, 'Vouliagmenis 61, 11566 Athens, Greece'), (5223, 40.605959, 22.929686, 'Vasilissis Olgas 30, 54633 Thessaloniki, Greece'), (5224, 37.024296, 22.103390, 'Psaron 95, 24125 Kalamata, Greece'), (5225, 37.963318, 23.691584, 'Solonos 121, 10668 Athens, Greece'), (5226, 37.987645, 23.730894, 'Aiolou 26, 11309 Athens, Greece'), (5227, 37.991640, 23.701176, 'Ermou 129, 11433 Athens, Greece'), (5228, 37.983906, 23.746512, 'Ermou 43, 11031 Athens, Greece'), (5229, 39.361063, 22.952892, 'Dimitriados 134, 38353 Volos, Greece'), (5230, 41.122144, 24.884377, '28is Oktovriou 11, 67112 Xanthi, Greece'), (5231, 38.021159, 23.736699, 'Stadiou 24, 11819 Athens, Greece'), (5232, 40.654162, 22.969641, 'Agias Sofias 88, 54654 Thessaloniki, Greece'), (5233, 39.615330, 19.912836, 'Nikiforou Theotoki 125, 49128 Corfu, Greece'), (5234, 37.021343, 22.107288, 'Aristomenous 66, 24119 Kalamata, Greece'), (5235, 35.361948, 25.151769, 'Dikaiosynis 81, 71256 Heraklion, Greece'), (5236, 37.501948, 22.373691, 'Kalamon 65, 22119 Tripoli, Greece'), (5237, 37.929359, 23.643981, 'Sotiros Dios 142, 18539 Piraeus, Greece'), (5238, 37.936544, 23.650887, 'Akti Miaouli 51, 18541 Piraeus, Greece'), (5239, 38.008174, 23.713075, 'Ermou 44, 11493 Athens, Greece'), (5240, 40.645148, 22.939766, 'Aristotelous 1, 54649 Thessaloniki, Greece'), (5241, 40.666569, 22.932835, 'Egnatia 25, 54626 Thessaloniki, Greece'), (5242, 40.648771, 22.942804, 'Vasilissis Olgas 10, 54654 Thessaloniki, Greece'), (5243, 37.983392, 23.702952, 'Panepistimiou 109, 10479 Athens, Greece'), (5244, 37.515768, 22.371093, 'Ethnikis Antistaseos 107, 22106 Tripoli, Greece'), (5245, 40.645706, 22.955910, 'Agias Sofias 16, 54628 Thessaloniki, Greece'), (5246, 37.985298, 23.757466, 'Kifisias 107, 11559 Athens, Greece'), (5247, 38.014154, 23.756631, 'Stadiou 134, 11355 Athens, Greece'), (5248, 37.992797, 23.733958, 'Adrianou 26, 10566 Athens, Greece'), (5249, 37.932329, 23.669231, 'Tsamadou 13, 18544 Piraeus, Greece'), (5250, 40.662182, 22.914257, 'Aristotelous 95, 54638 Thessaloniki, Greece'), (5251, 37.977565, 23.754556, 'Patision 146, 11056 Athens, Greece'), (5252, 38.240656, 21.735551, 'Gounari 45, 26456 Patras, Greece'), (5253, 37.932789, 23.655986, 'Akti Miaouli 104, 18544 Piraeus, Greece'), (5254, 37.037700, 22.104296, 'Psaron 7, 24101 Kalamata, Greece'), (5255, 38.025414, 23.768273, 'Solonos 53, 11631 Athens, Greece'), (5256, 40.654241, 22.922999, 'Aristotelous 123, 54651 Thessaloniki, Greece'), (5257, 38.011562, 23.771910, 'Patision 88, 11467 Athens, Greece'), (5258, 38.022268, 23.739004, 'Syngrou 115, 10953 Athens, Greece'), (5259, 40.614798, 22.967140, 'Vasilissis Olgas 74, 54646 Thessaloniki, Greece'), (5260, 37.964057, 23.642469, 'Tsamadou 106, 18533 Piraeus, Greece'), (5261, 40.664040, 22.923195, 'Vasilissis Olgas 106, 54646 Thessaloniki, Greece'), (5262, 41.141199, 24.883255, '28is Oktovriou 57, 67104 Xanthi, Greece'), (5263, 39.362525, 22.946129, 'Dimitriados 140, 38361 Volos, Greece'), (5264, 39.614834, 19.919632, 'Alexandras 77, 49115 Corfu, Greece'), (5265, 37.949391, 23.727107, 'Aiolou 126, 11473 Athens, Greece'), (5266, 37.940467, 23.749589, 'Adrianou 97, 11792 Athens, Greece'), (5267, 37.964393, 23.711282, 'Ermou 105, 11487 Athens, Greece'), (5268, 37.997286, 23.725556, 'Aiolou 61, 10444 Athens, Greece'), (5269, 37.967187, 23.751953, 'Ermou 81, 10552 Athens, Greece'), (5270, 38.026455, 23.703417, 'Panepistimiou 139, 10574 Athens, Greece'), (5271, 37.928402, 23.663182, 'Sotiros Dios 110, 18545 Piraeus, Greece'), (5272, 39.352139, 22.936246, 'Dimitriados 9, 38352 Volos, Greece'), (5273, 35.327670, 25.125483, 'Dikaiosynis 63, 71213 Heraklion, Greece'), (5274, 40.639713, 22.910184, 'Tsimiski 28, 54655 Thessaloniki, Greece'), (5275, 37.036799, 22.101711, 'Navarinou 44, 24110 Kalamata, Greece'), (5276, 38.005089, 23.698189, 'Aiolou 80, 10837 Athens, Greece'), (5277, 40.672397, 22.917399, 'Agias Sofias 50, 54630 Thessaloniki, Greece'), (5278, 37.947841, 23.641535, 'Sotiros Dios 103, 18535 Piraeus, Greece'), (5279, 37.940564, 23.660412, 'Iroon Polytechniou 78, 18537 Piraeus, Greece'), (5280, 37.972982, 23.768761, 'Syngrou 91, 10794 Athens, Greece'), (5281, 39.617391, 19.932182, 'Kapodistriou 109, 49128 Corfu, Greece'), (5282, 40.627703, 22.946252, 'Tsimiski 113, 54631 Thessaloniki, Greece'), (5283, 37.942491, 23.635601, 'Tsamadou 139, 18541 Piraeus, Greece'), (5284, 40.656116, 22.930841, 'Mitropoleos 12, 54622 Thessaloniki, Greece'), (5285, 35.359823, 25.162015, '1821 72, 71375 Heraklion, Greece'), (5286, 40.679073, 22.962921, 'Tsimiski 48, 54648 Thessaloniki, Greece'), (5287, 35.333147, 25.166747, 'Chortatson 31, 71401 Heraklion, Greece'), (5288, 39.353825, 22.960618, 'Iasonos 89, 38256 Volos, Greece'), (5289, 37.947111, 23.741561, 'Syngrou 117, 10991 Athens, Greece'), (5290, 37.945852, 23.771180, 'Patision 35, 11360 Athens, Greece'), (5291, 37.975685, 23.702164, 'Adrianou 136, 11422 Athens, Greece'), (5292, 35.347183, 25.156299, 'Chortatson 70, 71307 Heraklion, Greece'), (5293, 39.342336, 22.937179, 'Ermou 137, 38224 Volos, Greece'), (5294, 37.959095, 23.628404, 'Filonos 143, 18543 Piraeus, Greece'), (5295, 37.948832, 23.698360, 'Vouliagmenis 129, 10780 Athens, Greece'), (5296, 37.964085, 23.721291, 'Syngrou 117, 10712 Athens, Greece'), (5297, 35.359209, 25.141348, '1821 49, 71374 Heraklion, Greece'), (5298, 40.664142, 22.947460, 'Mitropoleos 30, 54645 Thessaloniki, Greece'), (5299, 38.023189, 23.742791, 'Ermou 64, 11766 Athens, Greece'), (5300, 40.615295, 22.975892, 'Tsimiski 123, 54624 Thessaloniki, Greece'), (5301, 38.253533, 21.720808, 'Agios Nikolaos 15, 26260 Patras, Greece'), (5302, 37.954127, 23.737913, 'Panepistimiou 117, 11387 Athens, Greece'), (5303, 37.950394, 23.725168, 'Syngrou 139, 11138 Athens, Greece'), (5304, 37.984049, 23.689802, 'Vouliagmenis 48, 11793 Athens, Greece'), (5305, 37.968199, 23.706855, 'Adrianou 74, 10891 Athens, Greece'), (5306, 38.017321, 23.744254, 'Ermou 145, 10679 Athens, Greece'), (5307, 38.017637, 23.750900, 'Vouliagmenis 54, 11138 Athens, Greece'), (5308, 35.318048, 25.136100, 'Evans 45, 71259 Heraklion, Greece'), (5309, 37.956819, 23.647341, 'Sotiros Dios 78, 18537 Piraeus, Greece'), (5310, 37.986045, 23.691736, 'Adrianou 92, 10606 Athens, Greece'), (5311, 37.944669, 23.637176, 'Filonos 111, 18541 Piraeus, Greece'), (5312, 37.923072, 23.652203, 'Karaiskou 144, 18534 Piraeus, Greece'), (5313, 38.020902, 23.760350, 'Panepistimiou 30, 11812 Athens, Greece'), (5314, 40.658440, 22.918347, 'Mitropoleos 26, 54640 Thessaloniki, Greece'), (5315, 37.965401, 23.637196, 'Iroon Polytechniou 8, 18545 Piraeus, Greece'), (5316, 37.955592, 23.769691, 'Adrianou 126, 10843 Athens, Greece'), (5317, 40.631996, 22.953391, 'Vasilissis Olgas 15, 54624 Thessaloniki, Greece'), (5318, 39.376197, 22.939855, 'Dimitriados 143, 38238 Volos, Greece'), (5319, 39.622007, 19.901743, 'Kapodistriou 66, 49116 Corfu, Greece'), (5320, 40.642844, 22.963040, 'Agias Sofias 51, 54650 Thessaloniki, Greece'), (5321, 37.020912, 22.109747, 'Faron 36, 24105 Kalamata, Greece'), (5322, 37.031047, 22.103061, 'Aristomenous 126, 24109 Kalamata, Greece'), (5323, 37.516364, 22.376140, '28is Oktovriou 138, 22124 Tripoli, Greece'), (5324, 38.017388, 23.753980, 'Syngrou 129, 10901 Athens, Greece'), (5325, 40.634520, 22.931263, 'Tsimiski 124, 54634 Thessaloniki, Greece'), (5326, 38.001720, 23.759573, 'Adrianou 25, 10937 Athens, Greece'), (5327, 37.027870, 22.131350, 'Navarinou 25, 24107 Kalamata, Greece'), (5328, 37.950744, 23.750699, 'Aiolou 127, 11393 Athens, Greece'), (5329, 35.318001, 25.166323, 'Chortatson 111, 71246 Heraklion, Greece'), (5330, 38.010055, 23.718994, 'Syngrou 107, 10809 Athens, Greece'), (5331, 37.963193, 23.737365, 'Ermou 102, 10904 Athens, Greece'), (5332, 37.982346, 23.730612, 'Adrianou 79, 11437 Athens, Greece'), (5333, 37.504428, 22.367508, 'Kalamon 26, 22116 Tripoli, Greece'), (5334, 37.942541, 23.659355, 'Karaiskou 77, 18540 Piraeus, Greece'), (5335, 37.979779, 23.733900, 'Stadiou 86, 11098 Athens, Greece'), (5336, 37.052971, 22.097629, 'Aristomenous 38, 24121 Kalamata, Greece'), (5337, 40.632254, 22.969069, 'Mitropoleos 35, 54624 Thessaloniki, Greece'), (5338, 37.948400, 23.640230, 'Akti Miaouli 47, 18536 Piraeus, Greece'), (5339, 37.984952, 23.709057, 'Patision 85, 10439 Athens, Greece'), (5340, 41.138353, 24.899224, 'Vasileos Konstantinou 92, 67133 Xanthi, Greece'), (5341, 37.934841, 23.662916, 'Filonos 37, 18545 Piraeus, Greece'), (5342, 37.949449, 23.626855, 'Akti Miaouli 66, 18532 Piraeus, Greece'), (5343, 37.965980, 23.690526, 'Patision 69, 11205 Athens, Greece'), (5344, 37.940303, 23.631280, 'Sotiros Dios 103, 18541 Piraeus, Greece'), (5345, 37.983916, 23.705337, 'Aiolou 22, 10611 Athens, Greece'), (5346, 38.246760, 21.722872, 'Ermou 29, 26404 Patras, Greece'), (5347, 40.635287, 22.908976, 'Egnatia 80, 54629 Thessaloniki, Greece'), (5348, 37.997402, 23.720812, 'Panepistimiou 18, 11765 Athens, Greece'), (5349, 37.520169, 22.374659, '28is Oktovriou 139, 22112 Tripoli, Greece'), (5350, 35.324507, 25.126116, 'Evans 39, 71377 Heraklion, Greece'), (5351, 40.677723, 22.917113, 'Vasilissis Olgas 81, 54643 Thessaloniki, Greece'), (5352, 37.957930, 23.690639, 'Patision 7, 10475 Athens, Greece'), (5353, 37.940119, 23.718695, 'Syngrou 53, 10862 Athens, Greece'), (5354, 37.959874, 23.638273, 'Iroon Polytechniou 118, 18535 Piraeus, Greece'), (5355, 38.017125, 23.687047, 'Vouliagmenis 37, 10892 Athens, Greece'), (5356, 37.947958, 23.657809, 'Sotiros Dios 59, 18544 Piraeus, Greece'), (5357, 39.345926, 22.956147, 'Iasonos 20, 38231 Volos, Greece'), (5358, 40.665351, 22.927558, 'Tsimiski 130, 54644 Thessaloniki, Greece'), (5359, 37.957801, 23.705423, 'Ermou 70, 11392 Athens, Greece'), (5360, 40.627049, 22.972935, 'Tsimiski 6, 54624 Thessaloniki, Greece'), (5361, 40.664859, 22.953422, 'Tsimiski 78, 54655 Thessaloniki, Greece'), (5362, 37.041717, 22.105649, 'Faron 144, 24110 Kalamata, Greece'), (5363, 37.956727, 23.626004, 'Akti Miaouli 28, 18539 Piraeus, Greece'), (5364, 38.269530, 21.754689, 'Agios Nikolaos 2, 26248 Patras, Greece'), (5365, 38.026694, 23.706674, 'Aiolou 137, 10982 Athens, Greece')""")

    # cur.execute('INSERT INTO users (name, created_at, countries) VALUES ("majk", "2026-11-28", "Albania")')

    # cur.execute('INSERT INTO users (name, created_at, countries) VALUES ("majk", "2026-11-28", "Albania"), ("eris", "2026-12-26", "USA"), ("elena", "2026-11-29", "Greece"), ("liam", "2026-11-30", "UK"), ("sofia", "2026-12-01", "Italy"), ("mateo", "2026-12-01", "Spain"), ("aria", "2026-12-02", "Germany"), ("noah", "2026-12-02", "Canada"), ("mila", "2026-12-03", "France"), ("leo", "2026-12-03", "Croatia"), ("nina", "2026-12-04", "Romania"), ("lucas", "2026-12-04", "Poland"), ("chloe", "2026-12-05", "Portugal"), ("arthur", "2026-12-05", "Netherlands"), ("zoe", "2026-12-06", "Belgium"), ("gabriel", "2026-12-06", "Sweden"), ("maya", "2026-12-07", "Norway"), ("oliver", "2026-12-07", "Denmark"), ("leila", "2026-12-08", "Austria"), ("ethan", "2026-12-08", "Switzerland"), ("clara", "2026-12-09", "Albania"), ("dion", "2026-12-09", "USA"), ("tea", "2026-12-10", "Greece"), ("arben", "2026-12-10", "UK"), ("klara", "2026-12-11", "Italy"), ("besnik", "2026-12-11", "Spain"), ("ilda", "2026-12-12", "Germany"), ("gent", "2026-12-12", "Canada"), ("ora", "2026-12-13", "France"), ("luan", "2026-12-13", "Croatia"), ("sara", "2026-12-14", "Romania"), ("flori", "2026-12-14", "Poland"), ("dea", "2026-12-15", "Portugal"), ("albi", "2026-12-15", "Netherlands"), ("ena", "2026-12-16", "Belgium"), ("endi", "2026-12-16", "Sweden"), ("rea", "2026-12-17", "Norway"), ("klea", "2026-12-17", "Denmark"), ("eni", "2026-12-18", "Austria"), ("jona", "2026-12-18", "Switzerland"), ("kejsi", "2026-12-19", "Albania"), ("kristi", "2026-12-19", "USA"), ("joana", "2026-12-20", "Greece"), ("denis", "2026-12-20", "UK"), ("alda", "2026-12-21", "Italy"), ("ersi", "2026-12-21", "Spain"), ("megi", "2026-12-22", "Germany"), ("redi", "2026-12-22", "Canada"), ("katerina", "2026-12-23", "France"), ("nikolas", "2026-12-23", "Croatia"), ("eleni", "2026-12-24", "Romania"), ("dimitris", "2026-12-24", "Poland"), ("sofia2", "2026-12-25", "Portugal"), ("alexandros", "2026-12-25", "Netherlands"), ("maria", "2026-12-26", "Belgium"), ("georgios", "2026-12-26", "Sweden"), ("ioanna", "2026-12-27", "Norway"), ("vasilis", "2026-12-27", "Denmark"), ("christina", "2026-12-28", "Austria"), ("panagiotis", "2026-12-28", "Switzerland"), ("daphne", "2026-11-28", "USA"), ("kostas", "2026-11-29", "Albania"), ("anastasia", "2026-11-30", "Greece"), ("petros", "2026-12-01", "UK"), ("irini", "2026-12-02", "Italy"), ("spyros", "2026-12-03", "Spain"), ("chrysa", "2026-12-04", "Germany"), ("michalis", "2026-12-05", "Canada"), ("marina", "2026-12-06", "France"), ("thanasis", "2026-12-07", "Croatia"), ("kiki", "2026-12-08", "Romania"), ("andreas", "2026-12-09", "Poland"), ("theodora", "2026-12-10", "Portugal"), ("stefanos", "2026-12-11", "Netherlands"), ("eva", "2026-12-12", "Belgium"), ("giannis", "2026-12-13", "Sweden"), ("melina", "2026-12-14", "Norway"), ("pavlos", "2026-12-15", "Denmark"), ("nadia", "2026-12-16", "Austria"), ("haris", "2026-12-17", "Switzerland"), ("roxi", "2026-12-18", "Albania"), ("tomas", "2026-12-19", "USA"), ("linnea", "2026-12-20", "Greece"), ("oscar", "2026-12-21", "UK"), ("freja", "2026-12-22", "Italy"), ("hugo", "2026-12-23", "Spain"), ("alma", "2026-12-24", "Germany"), ("axel", "2026-12-25", "Canada"), ("saga", "2026-12-26", "France"), ("casper", "2026-12-27", "Croatia"), ("signe", "2026-12-28", "Romania"), ("felix", "2026-11-29", "Poland"), ("astrid", "2026-12-01", "Portugal"), ("vincent", "2026-12-03", "Netherlands"), ("celine", "2026-12-05", "Belgium"), ("julian", "2026-12-07", "Sweden"), ("amara", "2026-12-09", "Norway"), ("soren", "2026-12-11", "Denmark"), ("tessa", "2026-12-14", "Austria"), ("zane", "2026-12-27", "Switzerland")')

    # cur.execute('INSERT INTO user_activity (user_id, login_date) VALUES (153, "2026-11-28"), (153, "2026-11-28"), (153, "2026-12-03"), (153, "2026-12-09"), (153, "2026-12-15"), (153, "2026-12-15"), (153, "2026-12-22"), (154, "2026-12-26"), (154, "2026-12-28"), (155, "2026-11-29"), (155, "2026-12-04"), (155, "2026-12-04"), (155, "2026-12-12"), (155, "2026-12-19"), (155, "2026-12-26"), (156, "2026-11-30"), (156, "2026-12-02"), (156, "2026-12-11"), (156, "2026-12-18"), (156, "2026-12-18"), (156, "2026-12-27"), (157, "2026-12-01"), (157, "2026-12-06"), (157, "2026-12-14"), (157, "2026-12-21"), (158, "2026-12-01"), (158, "2026-12-01"), (158, "2026-12-08"), (158, "2026-12-16"), (158, "2026-12-24"), (159, "2026-12-02"), (159, "2026-12-07"), (159, "2026-12-13"), (159, "2026-12-13"), (159, "2026-12-20"), (159, "2026-12-28"), (160, "2026-12-02"), (160, "2026-12-09"), (160, "2026-12-17"), (160, "2026-12-25"), (161, "2026-12-03"), (161, "2026-12-10"), (161, "2026-12-10"), (161, "2026-12-19"), (161, "2026-12-26"), (162, "2026-12-03"), (162, "2026-12-05"), (162, "2026-12-14"), (162, "2026-12-22"), (163, "2026-12-04"), (163, "2026-12-11"), (163, "2026-12-18"), (163, "2026-12-27"), (163, "2026-12-27"), (164, "2026-12-04"), (164, "2026-12-08"), (164, "2026-12-15"), (164, "2026-12-23"), (165, "2026-12-05"), (165, "2026-12-12"), (165, "2026-12-20"), (165, "2026-12-20"), (165, "2026-12-28"), (166, "2026-12-05"), (166, "2026-12-11"), (166, "2026-12-19"), (166, "2026-12-25"), (167, "2026-12-06"), (167, "2026-12-13"), (167, "2026-12-21"), (168, "2026-12-06"), (168, "2026-12-09"), (168, "2026-12-17"), (168, "2026-12-17"), (168, "2026-12-24"), (169, "2026-12-07"), (169, "2026-12-14"), (169, "2026-12-22"), (169, "2026-12-28"), (170, "2026-12-07"), (170, "2026-12-12"), (170, "2026-12-19"), (170, "2026-12-26"), (171, "2026-12-08"), (171, "2026-12-15"), (171, "2026-12-15"), (171, "2026-12-23"), (172, "2026-12-08"), (172, "2026-12-16"), (172, "2026-12-21"), (172, "2026-12-28"), (173, "2026-12-09"), (173, "2026-12-14"), (173, "2026-12-22"), (173, "2026-12-22"), (174, "2026-12-09"), (174, "2026-12-17"), (174, "2026-12-24"), (175, "2026-12-10"), (175, "2026-12-18"), (175, "2026-12-25"), (175, "2026-12-25"), (176, "2026-12-10"), (176, "2026-12-15"), (176, "2026-12-23"), (176, "2026-12-28"), (177, "2026-12-11"), (177, "2026-12-19"), (177, "2026-12-26"), (178, "2026-12-11"), (178, "2026-12-14"), (178, "2026-12-21"), (178, "2026-12-21"), (178, "2026-12-27"), (179, "2026-12-12"), (179, "2026-12-18"), (179, "2026-12-25"), (180, "2026-12-12"), (180, "2026-12-20"), (180, "2026-12-27"), (181, "2026-12-13"), (181, "2026-12-17"), (181, "2026-12-24"), (181, "2026-12-24"), (182, "2026-12-13"), (182, "2026-12-21"), (182, "2026-12-28"), (183, "2026-12-14"), (183, "2026-12-19"), (183, "2026-12-26"), (184, "2026-12-14"), (184, "2026-12-22"), (184, "2026-12-22"), (184, "2026-12-28"), (185, "2026-12-15"), (185, "2026-12-20"), (185, "2026-12-27"), (186, "2026-12-15"), (186, "2026-12-23"), (186, "2026-12-28"), (187, "2026-12-16"), (187, "2026-12-21"), (187, "2026-12-21"), (187, "2026-12-26"), (188, "2026-12-16"), (188, "2026-12-22"), (188, "2026-12-28"), (189, "2026-12-17"), (189, "2026-12-23"), (189, "2026-12-27"), (190, "2026-12-17"), (190, "2026-12-24"), (190, "2026-12-24"), (190, "2026-12-28"), (191, "2026-12-18"), (191, "2026-12-22"), (191, "2026-12-26"), (192, "2026-12-18"), (192, "2026-12-25"), (192, "2026-12-28"), (193, "2026-12-19"), (193, "2026-12-23"), (193, "2026-12-23"), (193, "2026-12-27"), (194, "2026-12-19"), (194, "2026-12-24"), (194, "2026-12-28"), (195, "2026-12-20"), (195, "2026-12-25"), (195, "2026-12-25"), (196, "2026-12-20"), (196, "2026-12-24"), (196, "2026-12-28"), (197, "2026-12-21"), (197, "2026-12-26"), (198, "2026-12-21"), (198, "2026-12-25"), (198, "2026-12-25"), (198, "2026-12-28"), (199, "2026-12-22"), (199, "2026-12-26"), (200, "2026-12-22"), (200, "2026-12-27"), (201, "2026-12-23"), (201, "2026-12-26"), (201, "2026-12-26"), (202, "2026-12-23"), (202, "2026-12-27"), (203, "2026-12-24"), (203, "2026-12-28"), (204, "2026-12-24"), (204, "2026-12-27"), (204, "2026-12-27"), (205, "2026-12-25"), (205, "2026-12-28"), (206, "2026-12-25"), (206, "2026-12-27"), (207, "2026-12-26"), (207, "2026-12-28"), (207, "2026-12-28"), (208, "2026-12-26"), (208, "2026-12-28"), (209, "2026-12-27"), (209, "2026-12-28"), (210, "2026-12-27"), (210, "2026-12-28"), (210, "2026-12-28"), (211, "2026-12-28"), (212, "2026-12-28"), (213, "2026-11-28"), (213, "2026-12-04"), (213, "2026-12-11"), (213, "2026-12-11"), (213, "2026-12-19"), (213, "2026-12-26"), (214, "2026-11-29"), (214, "2026-12-05"), (214, "2026-12-13"), (214, "2026-12-21"), (215, "2026-11-30"), (215, "2026-12-07"), (215, "2026-12-15"), (215, "2026-12-15"), (215, "2026-12-23"), (216, "2026-12-01"), (216, "2026-12-08"), (216, "2026-12-16"), (216, "2026-12-25"), (217, "2026-12-02"), (217, "2026-12-10"), (217, "2026-12-18"), (217, "2026-12-18"), (217, "2026-12-27"), (218, "2026-12-03"), (218, "2026-12-11"), (218, "2026-12-20"), (218, "2026-12-28"), (219, "2026-12-04"), (219, "2026-12-12"), (219, "2026-12-21"), (219, "2026-12-21"), (220, "2026-12-05"), (220, "2026-12-14"), (220, "2026-12-22"), (220, "2026-12-28"), (221, "2026-12-06"), (221, "2026-12-15"), (221, "2026-12-23"), (222, "2026-12-07"), (222, "2026-12-16"), (222, "2026-12-24"), (222, "2026-12-24"), (223, "2026-12-08"), (223, "2026-12-17"), (223, "2026-12-25"), (224, "2026-12-09"), (224, "2026-12-18"), (224, "2026-12-26"), (225, "2026-12-10"), (225, "2026-12-19"), (225, "2026-12-27"), (225, "2026-12-27"), (226, "2026-12-11"), (226, "2026-12-20"), (226, "2026-12-28"), (227, "2026-12-12"), (227, "2026-12-21"), (227, "2026-12-26"), (228, "2026-12-13"), (228, "2026-12-22"), (228, "2026-12-22"), (228, "2026-12-27"), (229, "2026-12-14"), (229, "2026-12-23"), (229, "2026-12-28"), (230, "2026-12-15"), (230, "2026-12-24"), (230, "2026-12-27"), (231, "2026-12-16"), (231, "2026-12-22"), (231, "2026-12-22"), (231, "2026-12-28"), (232, "2026-12-17"), (232, "2026-12-23"), (232, "2026-12-27"), (233, "2026-12-18"), (233, "2026-12-24"), (233, "2026-12-28"), (234, "2026-12-19"), (234, "2026-12-25"), (234, "2026-12-25"), (234, "2026-12-28"), (235, "2026-12-20"), (235, "2026-12-26"), (236, "2026-12-21"), (236, "2026-12-27"), (237, "2026-12-22"), (237, "2026-12-25"), (237, "2026-12-25"), (237, "2026-12-28"), (238, "2026-12-23"), (238, "2026-12-26"), (239, "2026-12-24"), (239, "2026-12-27"), (240, "2026-12-25"), (240, "2026-12-28"), (240, "2026-12-28"), (241, "2026-12-26"), (241, "2026-12-28"), (242, "2026-12-27"), (242, "2026-12-28"), (243, "2026-12-27"), (243, "2026-12-28"), (243, "2026-12-28"), (244, "2026-12-28"), (245, "2026-11-29"), (215, "2026-12-06"), (245, "2026-12-14"), (245, "2026-12-22"), (245, "2026-12-22"), (246, "2026-12-01"), (246, "2026-12-09"), (246, "2026-12-18"), (246, "2026-12-27"), (247, "2026-12-03"), (247, "2026-12-12"), (247, "2026-12-20"), (247, "2026-12-20"), (247, "2026-12-28"), (248, "2026-12-05"), (248, "2026-12-14"), (248, "2026-12-23"), (249, "2026-12-07"), (249, "2026-12-16"), (249, "2026-12-25"), (249, "2026-12-25"), (250, "2026-12-09"), (250, "2026-12-19"), (250, "2026-12-28"), (251, "2026-12-11"), (251, "2026-12-21"), (251, "2026-12-27"), (252, "2026-12-27"), (252, "2026-12-28"), (252, "2026-12-28")')

    # cur.execute('INSERT INTO user_activity (user_id, login_date, device_category) VALUES (153, "2026-11-28", "Mobile"), (153, "2026-11-28", "Desktop"), (153, "2026-12-03", "Mobile"), (153, "2026-12-09", "Tablet"), (153, "2026-12-15", "Mobile"), (153, "2026-12-15", "Smart TV"), (153, "2026-12-22", "Desktop"), (154, "2026-12-26", "Mobile"), (154, "2026-12-28", "Mobile"), (155, "2026-11-29", "Desktop"), (155, "2026-12-04", "Mobile"), (155, "2026-12-04", "Tablet"), (155, "2026-12-12", "Mobile"), (155, "2026-12-19", "Smart TV"), (155, "2026-12-26", "Mobile"), (156, "2026-11-30", "Mobile"), (156, "2026-12-02", "Desktop"), (156, "2026-12-11", "Mobile"), (156, "2026-12-18", "Tablet"), (156, "2026-12-18", "Mobile"), (156, "2026-12-27", "Desktop"), (157, "2026-12-01", "Mobile"), (157, "2026-12-06", "Smart TV"), (157, "2026-12-14", "Desktop"), (157, "2026-12-21", "Mobile"), (158, "2026-12-01", "Tablet"), (158, "2026-12-01", "Mobile"), (158, "2026-12-08", "Desktop"), (158, "2026-12-16", "Mobile"), (158, "2026-12-24", "Smart TV"), (159, "2026-12-02", "Mobile"), (159, "2026-12-07", "Desktop"), (159, "2026-12-13", "Mobile"), (159, "2026-12-13", "Tablet"), (159, "2026-12-20", "Mobile"), (159, "2026-12-28", "Desktop"), (160, "2026-12-02", "Mobile"), (160, "2026-12-09", "Smart TV"), (160, "2026-12-17", "Mobile"), (160, "2026-12-25", "Tablet"), (161, "2026-12-03", "Desktop"), (161, "2026-12-10", "Mobile"), (161, "2026-12-10", "Desktop"), (161, "2026-12-19", "Mobile"), (161, "2026-12-26", "Smart TV"), (162, "2026-12-03", "Mobile"), (162, "2026-12-05", "Tablet"), (162, "2026-12-14", "Desktop"), (162, "2026-12-22", "Mobile"), (163, "2026-12-04", "Mobile"), (163, "2026-12-11", "Smart TV"), (163, "2026-12-18", "Desktop"), (163, "2026-12-27", "Mobile"), (163, "2026-12-27", "Tablet"), (164, "2026-12-04", "Mobile"), (164, "2026-12-08", "Desktop"), (164, "2026-12-15", "Mobile"), (164, "2026-12-23", "Smart TV"), (165, "2026-12-05", "Mobile"), (165, "2026-12-12", "Tablet"), (165, "2026-12-20", "Desktop"), (165, "2026-12-20", "Mobile"), (165, "2026-12-28", "Mobile"), (166, "2026-12-05", "Desktop"), (166, "2026-12-11", "Mobile"), (166, "2026-12-19", "Smart TV"), (166, "2026-12-25", "Tablet"), (167, "2026-12-06", "Mobile"), (167, "2026-12-13", "Desktop"), (167, "2026-12-21", "Mobile"), (168, "2026-12-06", "Tablet"), (168, "2026-12-09", "Mobile"), (168, "2026-12-17", "Smart TV"), (168, "2026-12-17", "Desktop"), (168, "2026-12-24", "Mobile"), (169, "2026-12-07", "Mobile"), (169, "2026-12-14", "Desktop"), (169, "2026-12-22", "Tablet"), (169, "2026-12-28", "Mobile"), (170, "2026-12-07", "Smart TV"), (170, "2026-12-12", "Mobile"), (170, "2026-12-19", "Desktop"), (170, "2026-12-26", "Mobile"), (171, "2026-12-08", "Tablet"), (171, "2026-12-15", "Mobile"), (171, "2026-12-15", "Smart TV"), (171, "2026-12-23", "Desktop"), (172, "2026-12-08", "Mobile"), (172, "2026-12-16", "Desktop"), (172, "2026-12-21", "Mobile"), (172, "2026-12-28", "Tablet"), (173, "2026-12-09", "Mobile"), (173, "2026-12-14", "Smart TV"), (173, "2026-12-22", "Desktop"), (173, "2026-12-22", "Mobile"), (174, "2026-12-09", "Tablet"), (174, "2026-12-17", "Mobile"), (174, "2026-12-24", "Desktop"), (175, "2026-12-10", "Mobile"), (175, "2026-12-18", "Smart TV"), (175, "2026-12-25", "Desktop"), (175, "2026-12-25", "Mobile"), (176, "2026-12-10", "Tablet"), (176, "2026-12-15", "Mobile"), (176, "2026-12-23", "Desktop"), (176, "2026-12-28", "Mobile"), (177, "2026-12-11", "Smart TV"), (177, "2026-12-19", "Mobile"), (177, "2026-12-26", "Desktop"), (178, "2026-12-11", "Mobile"), (178, "2026-12-14", "Tablet"), (178, "2026-12-21", "Mobile"), (178, "2026-12-21", "Smart TV"), (178, "2026-12-27", "Desktop"), (179, "2026-12-12", "Mobile"), (179, "2026-12-18", "Desktop"), (179, "2026-12-25", "Mobile"), (180, "2026-12-12", "Tablet"), (180, "2026-12-20", "Mobile"), (180, "2026-12-27", "Smart TV"), (181, "2026-12-13", "Desktop"), (181, "2026-12-17", "Mobile"), (181, "2026-12-24", "Tablet"), (181, "2026-12-24", "Mobile"), (182, "2026-12-13", "Smart TV"), (182, "2026-12-21", "Desktop"), (182, "2026-12-28", "Mobile"), (183, "2026-12-14", "Mobile"), (183, "2026-12-19", "Tablet"), (183, "2026-12-26", "Desktop"), (184, "2026-12-14", "Mobile"), (184, "2026-12-22", "Smart TV"), (184, "2026-12-22", "Mobile"), (184, "2026-12-28", "Desktop"), (185, "2026-12-15", "Tablet"), (185, "2026-12-20", "Mobile"), (185, "2026-12-27", "Desktop"), (186, "2026-12-15", "Mobile"), (186, "2026-12-23", "Smart TV"), (186, "2026-12-28", "Mobile"), (187, "2026-12-16", "Desktop"), (187, "2026-12-21", "Tablet"), (187, "2026-12-21", "Mobile"), (187, "2026-12-26", "Smart TV"), (188, "2026-12-16", "Mobile"), (188, "2026-12-22", "Desktop"), (188, "2026-12-28", "Mobile"), (189, "2026-12-17", "Tablet"), (189, "2026-12-23", "Mobile"), (189, "2026-12-27", "Desktop"), (190, "2026-12-17", "Smart TV"), (190, "2026-12-24", "Mobile"), (190, "2026-12-24", "Desktop"), (190, "2026-12-28", "Mobile"), (191, "2026-12-18", "Tablet"), (191, "2026-12-22", "Mobile"), (191, "2026-12-26", "Smart TV"), (192, "2026-12-18", "Desktop"), (192, "2026-12-25", "Mobile"), (192, "2026-12-28", "Tablet"), (193, "2026-12-19", "Mobile"), (193, "2026-12-23", "Desktop"), (193, "2026-12-23", "Smart TV"), (193, "2026-12-27", "Mobile"), (194, "2026-12-19", "Tablet"), (194, "2026-12-24", "Mobile"), (194, "2026-12-28", "Desktop"), (195, "2026-12-20", "Mobile"), (195, "2026-12-25", "Smart TV"), (195, "2026-12-25", "Mobile"), (196, "2026-12-20", "Desktop"), (196, "2026-12-24", "Tablet"), (196, "2026-12-28", "Mobile"), (197, "2026-12-21", "Smart TV"), (197, "2026-12-26", "Desktop"), (198, "2026-12-21", "Mobile"), (198, "2026-12-25", "Tablet"), (198, "2026-12-25", "Mobile"), (198, "2026-12-28", "Desktop"), (199, "2026-12-22", "Smart TV"), (199, "2026-12-26", "Mobile"), (200, "2026-12-22", "Desktop"), (200, "2026-12-27", "Mobile"), (201, "2026-12-23", "Tablet"), (201, "2026-12-26", "Mobile"), (201, "2026-12-26", "Smart TV"), (202, "2026-12-23", "Desktop"), (202, "2026-12-27", "Mobile"), (203, "2026-12-24", "Tablet"), (203, "2026-12-28", "Mobile"), (204, "2026-12-24", "Smart TV"), (204, "2026-12-27", "Desktop"), (204, "2026-12-27", "Mobile"), (205, "2026-12-25", "Tablet"), (205, "2026-12-28", "Mobile"), (206, "2026-12-25", "Desktop"), (206, "2026-12-27", "Smart TV"), (207, "2026-12-26", "Mobile"), (207, "2026-12-28", "Tablet"), (207, "2026-12-28", "Mobile"), (208, "2026-12-26", "Desktop"), (208, "2026-12-28", "Smart TV"), (209, "2026-12-27", "Mobile"), (209, "2026-12-28", "Tablet"), (210, "2026-12-27", "Desktop"), (210, "2026-12-28", "Mobile"), (210, "2026-12-28", "Smart TV"), (211, "2026-12-28", "Mobile"), (212, "2026-12-28", "Desktop"), (213, "2026-11-28", "Mobile"), (213, "2026-12-04", "Tablet"), (213, "2026-12-11", "Desktop"), (213, "2026-12-11", "Mobile"), (213, "2026-12-19", "Smart TV"), (213, "2026-12-26", "Mobile"), (214, "2026-11-29", "Desktop"), (214, "2026-12-05", "Mobile"), (214, "2026-12-13", "Tablet"), (214, "2026-12-21", "Mobile"), (215, "2026-11-30", "Smart TV"), (215, "2026-12-07", "Desktop"), (215, "2026-12-15", "Mobile"), (215, "2026-12-15", "Tablet"), (215, "2026-12-23", "Mobile"), (216, "2026-12-01", "Desktop"), (216, "2026-12-08", "Mobile"), (216, "2026-12-16", "Smart TV"), (216, "2026-12-25", "Mobile"), (217, "2026-12-02", "Tablet"), (217, "2026-12-10", "Desktop"), (217, "2026-12-18", "Mobile"), (217, "2026-12-18", "Smart TV"), (217, "2026-12-27", "Mobile"), (218, "2026-12-03", "Desktop"), (218, "2026-12-11", "Tablet"), (218, "2026-12-20", "Mobile"), (218, "2026-12-28", "Smart TV"), (219, "2026-12-04", "Mobile"), (219, "2026-12-12", "Desktop"), (219, "2026-12-21", "Mobile"), (219, "2026-12-21", "Tablet"), (220, "2026-12-05", "Smart TV"), (220, "2026-12-14", "Mobile"), (220, "2026-12-22", "Desktop"), (220, "2026-12-28", "Mobile"), (221, "2026-12-06", "Tablet"), (221, "2026-12-15", "Mobile"), (221, "2026-12-23", "Smart TV"), (222, "2026-12-07", "Desktop"), (222, "2026-12-16", "Mobile"), (222, "2026-12-24", "Tablet"), (222, "2026-12-24", "Mobile"), (223, "2026-12-08", "Smart TV"), (223, "2026-12-17", "Desktop"), (223, "2026-12-25", "Mobile")')

    # cur.execute('INSERT INTO product_views (user_id, product_id, view_date, device_category) VALUES (32, 15, "2026-12-01", "Desktop"), (32, 16, "2026-12-01", "Desktop"), (33, 18, "2026-12-02", "Mobile"), (NULL, 17, "2026-12-03", "Mobile"), (35, 20, "2026-12-04", "Mobile"), (36, 13, "2026-12-05", "Desktop"), (36, 14, "2026-12-05", "Desktop"), (37, 19, "2026-12-06", "Smart TV"), (38, 10, "2026-12-07", "Mobile"), (39, 21, "2026-12-08", "Tablet"), (40, 28, "2026-12-09", "Tablet"), (41, 11, "2026-12-10", "Desktop"), (NULL, 22, "2026-12-11", "Desktop"), (43, 27, "2026-12-12", "Smart TV"), (44, 33, "2026-12-13", "Desktop"), (44, 32, "2026-12-13", "Desktop"), (45, 26, "2026-12-14", "Smart TV"), (46, 12, "2026-12-15", "Desktop"), (47, 25, "2026-12-16", "Mobile"), (48, 29, "2026-12-17", "Smart TV"), (49, 23, "2026-12-18", "Desktop"), (50, 24, "2026-12-19", "Desktop"), (51, 30, "2026-12-20", "Mobile"), (52, 31, "2026-12-21", "Mobile"), (53, 34, "2026-12-22", "Desktop"), (54, 16, "2026-12-23", "Desktop"), (55, 14, "2026-12-24", "Tablet"), (56, 18, "2026-12-25", "Mobile"), (56, 20, "2026-12-25", "Mobile"), (57, 15, "2026-12-26", "Desktop"), (NULL, 17, "2026-12-27", "Mobile"), (59, 19, "2026-12-28", "Smart TV"), (60, 10, "2026-12-29", "Mobile"), (61, 21, "2026-12-30", "Tablet"), (62, 22, "2026-12-31", "Desktop"), (63, 27, "2027-01-01", "Smart TV"), (64, 33, "2027-01-02", "Desktop"), (65, 32, "2027-01-03", "Mobile"), (66, 28, "2027-01-04", "Tablet"), (67, 11, "2027-01-05", "Desktop"), (68, 13, "2027-01-06", "Desktop"), (69, 25, "2027-01-07", "Mobile"), (70, 26, "2027-01-08", "Smart TV"), (70, 27, "2027-01-08", "Smart TV"), (71, 12, "2027-01-09", "Desktop"), (72, 23, "2027-01-10", "Desktop"), (73, 24, "2027-01-11", "Desktop"), (74, 29, "2027-01-12", "Smart TV"), (75, 30, "2027-01-13", "Mobile"), (76, 31, "2027-01-14", "Mobile"), (77, 34, "2027-01-15", "Desktop"), (78, 16, "2027-01-16", "Desktop"), (79, 14, "2027-01-17", "Desktop"), (80, 20, "2027-01-18", "Mobile"), (81, 18, "2027-01-19", "Mobile"), (NULL, 17, "2027-01-20", "Tablet"), (83, 15, "2027-01-21", "Desktop"), (84, 19, "2027-01-22", "Smart TV"), (85, 21, "2027-01-23", "Tablet"), (86, 10, "2027-01-24", "Mobile"), (86, 25, "2027-01-24", "Mobile"), (87, 22, "2027-01-25", "Desktop"), (88, 28, "2027-01-26", "Tablet"), (89, 32, "2027-01-27", "Mobile"), (90, 33, "2027-01-28", "Desktop"), (91, 27, "2027-01-29", "Smart TV"), (92, 11, "2027-01-30", "Desktop"), (93, 13, "2027-01-31", "Desktop"), (94, 23, "2027-02-01", "Desktop"), (95, 24, "2027-02-02", "Desktop"), (96, 26, "2027-02-03", "Smart TV"), (97, 29, "2027-02-04", "Smart TV"), (98, 12, "2027-02-05", "Desktop"), (99, 30, "2027-02-06", "Mobile"), (100, 31, "2027-02-07", "Mobile"), (101, 34, "2027-02-08", "Desktop"), (102, 16, "2027-02-09", "Desktop"), (103, 14, "2027-02-10", "Desktop"), (104, 18, "2027-02-11", "Mobile"), (105, 20, "2027-02-12", "Mobile"), (106, 17, "2027-02-13", "Mobile"), (106, 32, "2027-02-13", "Mobile"), (107, 15, "2027-02-14", "Desktop"), (108, 19, "2027-02-15", "Smart TV"), (109, 21, "2027-02-16", "Tablet"), (110, 10, "2027-02-17", "Mobile"), (111, 22, "2027-02-18", "Desktop"), (112, 25, "2027-02-19", "Mobile"), (113, 27, "2027-02-20", "Smart TV"), (114, 28, "2027-02-21", "Tablet"), (115, 33, "2027-02-22", "Desktop"), (116, 11, "2027-02-23", "Desktop"), (117, 13, "2027-02-24", "Desktop"), (118, 23, "2027-02-25", "Desktop"), (119, 24, "2027-02-26", "Desktop"), (120, 26, "2027-02-27", "Smart TV"), (121, 29, "2027-02-28", "Smart TV"), (122, 12, "2027-03-01", "Desktop"), (123, 30, "2027-03-02", "Mobile"), (124, 31, "2027-03-03", "Mobile"), (125, 34, "2027-03-04", "Desktop"), (126, 16, "2027-03-05", "Desktop"), (126, 14, "2027-03-05", "Desktop"), (127, 18, "2027-03-06", "Mobile"), (128, 20, "2027-03-07", "Mobile"), (129, 17, "2027-03-08", "Tablet"), (130, 15, "2027-03-09", "Desktop"), (131, 19, "2027-03-10", "Smart TV"), (132, 21, "2027-03-11", "Tablet"), (133, 10, "2027-03-12", "Mobile"), (134, 22, "2027-03-13", "Desktop"), (135, 25, "2027-03-14", "Mobile"), (136, 27, "2027-03-15", "Smart TV"), (137, 28, "2027-03-16", "Tablet"), (138, 32, "2027-03-17", "Mobile"), (139, 33, "2027-03-18", "Desktop"), (140, 11, "2027-03-19", "Desktop"), (141, 13, "2027-03-20", "Desktop"), (142, 23, "2027-03-21", "Desktop"), (143, 24, "2027-03-22", "Desktop"), (144, 26, "2027-03-23", "Smart TV"), (145, 29, "2027-03-24", "Smart TV"), (146, 12, "2027-03-25", "Desktop"), (146, 22, "2027-03-25", "Desktop"), (147, 30, "2027-03-26", "Mobile"), (148, 31, "2027-03-27", "Mobile"), (149, 34, "2027-03-28", "Desktop"), (150, 16, "2027-03-29", "Desktop"), (151, 14, "2027-03-30", "Desktop"), (152, 18, "2027-03-31", "Mobile"), (153, 20, "2027-04-01", "Mobile"), (154, 17, "2027-04-02", "Mobile"), (155, 15, "2027-04-03", "Desktop"), (156, 19, "2027-04-04", "Smart TV"), (157, 21, "2027-04-05", "Tablet"), (158, 10, "2027-04-06", "Mobile"), (159, 25, "2027-04-07", "Mobile"), (160, 27, "2027-04-08", "Smart TV"), (161, 28, "2027-04-09", "Tablet"), (162, 32, "2027-04-10", "Mobile"), (163, 33, "2027-04-11", "Desktop"), (164, 11, "2027-04-12", "Desktop"), (165, 13, "2027-04-13", "Desktop"), (166, 23, "2027-04-14", "Desktop"), (166, 24, "2027-04-14", "Desktop"), (167, 26, "2027-04-15", "Smart TV"), (168, 29, "2027-04-16", "Smart TV"), (169, 12, "2027-04-17", "Desktop"), (170, 30, "2027-04-18", "Mobile"), (171, 31, "2027-04-19", "Mobile"), (172, 34, "2027-04-20", "Desktop"), (173, 16, "2027-04-21", "Desktop"), (174, 14, "2027-04-22", "Tablet"), (175, 18, "2027-04-23", "Mobile"), (176, 20, "2027-04-24", "Mobile"), (177, 17, "2027-04-25", "Mobile"), (178, 15, "2027-04-26", "Desktop"), (179, 19, "2027-04-27", "Smart TV"), (180, 21, "2027-04-28", "Tablet"), (181, 10, "2027-04-29", "Mobile"), (182, 22, "2027-04-30", "Desktop"), (183, 25, "2027-05-01", "Mobile"), (184, 27, "2027-05-02", "Smart TV"), (185, 28, "2027-05-03", "Tablet"), (186, 32, "2027-05-04", "Mobile"), (186, 33, "2027-05-04", "Desktop"), (187, 11, "2027-05-05", "Desktop"), (188, 13, "2027-05-06", "Desktop"), (189, 23, "2027-05-07", "Desktop"), (190, 24, "2027-05-08", "Desktop"), (191, 26, "2027-05-09", "Smart TV"), (192, 29, "2027-05-10", "Smart TV"), (193, 12, "2027-05-11", "Desktop"), (194, 30, "2027-05-12", "Mobile"), (195, 31, "2027-05-13", "Mobile"), (196, 34, "2027-05-14", "Desktop"), (197, 16, "2027-05-15", "Desktop"), (198, 14, "2027-05-16", "Desktop"), (199, 18, "2027-05-17", "Mobile"), (200, 20, "2027-05-18", "Mobile"), (201, 17, "2027-05-19", "Mobile"), (202, 15, "2027-05-20", "Desktop"), (203, 19, "2027-05-21", "Smart TV"), (204, 21, "2027-05-22", "Tablet"), (205, 10, "2027-05-23", "Mobile"), (206, 22, "2027-05-24", "Desktop"), (206, 23, "2027-05-24", "Desktop"), (207, 25, "2027-05-25", "Mobile"), (208, 27, "2027-05-26", "Smart TV"), (209, 28, "2027-05-27", "Tablet"), (210, 32, "2027-05-28", "Mobile"), (211, 33, "2027-05-29", "Desktop"), (212, 11, "2027-05-30", "Desktop"), (213, 13, "2027-05-31", "Desktop"), (214, 24, "2027-06-01", "Desktop"), (215, 26, "2027-06-02", "Smart TV"), (216, 29, "2027-06-03", "Smart TV"), (217, 12, "2027-06-04", "Desktop"), (218, 30, "2027-06-05", "Mobile"), (219, 31, "2027-06-06", "Mobile"), (220, 34, "2027-06-07", "Desktop"), (221, 16, "2027-06-08", "Desktop"), (222, 14, "2027-06-09", "Desktop"), (223, 18, "2027-06-10", "Mobile"), (224, 20, "2027-06-11", "Mobile"), (225, 17, "2027-06-12", "Mobile"), (226, 15, "2027-06-13", "Desktop"), (226, 16, "2027-06-13", "Desktop"), (227, 19, "2027-06-14", "Smart TV"), (228, 21, "2027-06-15", "Tablet"), (229, 10, "2027-06-16", "Mobile"), (230, 22, "2027-06-17", "Desktop"), (231, 25, "2027-06-18", "Mobile"), (232, 27, "2027-06-19", "Smart TV"), (233, 28, "2027-06-20", "Tablet"), (234, 32, "2027-06-21", "Mobile"), (235, 33, "2027-06-22", "Desktop"), (236, 11, "2027-06-23", "Desktop"), (237, 13, "2027-06-24", "Desktop"), (238, 23, "2027-06-25", "Desktop"), (239, 24, "2027-06-26", "Desktop"), (240, 26, "2027-06-27", "Smart TV"), (241, 29, "2027-06-28", "Smart TV"), (242, 12, "2027-06-29", "Desktop"), (243, 30, "2027-06-30", "Mobile"), (244, 31, "2027-07-01", "Mobile"), (245, 34, "2027-07-02", "Desktop"), (246, 16, "2027-07-03", "Desktop"), (246, 33, "2027-07-03", "Desktop"), (247, 14, "2027-07-04", "Tablet"), (248, 18, "2027-07-05", "Mobile"), (249, 20, "2027-07-06", "Mobile"), (250, 17, "2027-07-07", "Mobile"), (251, 15, "2027-07-08", "Desktop"), (252, 19, "2027-07-09", "Smart TV"), (32, 20, "2027-07-10", "Mobile"), (35, 18, "2027-07-11", "Mobile"), (38, 14, "2027-07-12", "Desktop"), (41, 16, "2027-07-13", "Desktop"), (44, 21, "2027-07-14", "Tablet"), (47, 27, "2027-07-15", "Smart TV"), (50, 28, "2027-07-16", "Tablet"), (53, 32, "2027-07-17", "Mobile"), (56, 15, "2027-07-18", "Desktop"), (59, 17, "2027-07-19", "Mobile"), (62, 23, "2027-07-20", "Desktop"), (65, 24, "2027-07-21", "Desktop"), (66, 25, "2027-07-21", "Mobile"), (68, 26, "2027-07-22", "Smart TV"), (71, 29, "2027-07-23", "Smart TV"), (74, 12, "2027-07-24", "Desktop"), (77, 30, "2027-07-25", "Mobile"), (80, 31, "2027-07-26", "Mobile"), (83, 34, "2027-07-27", "Desktop"), (86, 16, "2027-07-28", "Desktop"), (89, 14, "2027-07-29", "Desktop"), (92, 18, "2027-07-30", "Mobile"), (95, 20, "2027-07-31", "Mobile"), (98, 17, "2027-08-01", "Tablet"), (101, 15, "2027-08-02", "Desktop"), (104, 19, "2027-08-03", "Smart TV"), (107, 21, "2027-08-04", "Tablet"), (110, 10, "2027-08-05", "Mobile"), (113, 22, "2027-08-06", "Desktop"), (116, 25, "2027-08-07", "Mobile"), (119, 27, "2027-08-08", "Smart TV"), (122, 28, "2027-08-09", "Tablet"), (125, 32, "2027-08-10", "Mobile"), (125, 33, "2027-08-10", "Desktop"), (128, 11, "2027-08-11", "Desktop"), (131, 13, "2027-08-12", "Desktop"), (134, 23, "2027-08-13", "Desktop"), (137, 24, "2027-08-14", "Desktop"), (140, 26, "2027-08-15", "Smart TV"), (143, 29, "2027-08-16", "Smart TV"), (146, 12, "2027-08-17", "Desktop"), (149, 30, "2027-08-18", "Mobile"), (152, 31, "2027-08-19", "Mobile"), (155, 34, "2027-08-20", "Desktop"), (158, 16, "2027-08-21", "Desktop"), (161, 14, "2027-08-22", "Desktop"), (164, 18, "2027-08-23", "Mobile"), (167, 20, "2027-08-24", "Mobile"), (170, 17, "2027-08-25", "Mobile"), (173, 15, "2027-08-26", "Desktop"), (176, 19, "2027-08-27", "Smart TV"), (179, 21, "2027-08-28", "Tablet"), (182, 10, "2027-08-29", "Mobile"), (185, 22, "2027-08-30", "Desktop"), (188, 25, "2027-08-31", "Mobile"), (188, 27, "2027-08-31", "Smart TV"), (191, 28, "2027-09-01", "Tablet"), (194, 32, "2027-09-02", "Mobile"), (197, 33, "2027-09-03", "Desktop"), (200, 11, "2027-09-04", "Desktop"), (203, 13, "2027-09-05", "Desktop"), (206, 23, "2027-09-06", "Desktop"), (209, 24, "2027-09-07", "Desktop"), (212, 26, "2027-09-08", "Smart TV"), (215, 29, "2027-09-09", "Smart TV"), (218, 12, "2027-09-10", "Desktop"), (221, 30, "2027-09-11", "Mobile"), (224, 31, "2027-09-12", "Mobile"), (227, 34, "2027-09-13", "Desktop"), (230, 16, "2027-09-14", "Desktop"), (233, 14, "2027-09-15", "Tablet"), (236, 18, "2027-09-16", "Mobile"), (239, 20, "2027-09-17", "Mobile"), (242, 17, "2027-09-18", "Mobile"), (245, 15, "2027-09-19", "Desktop"), (248, 19, "2027-09-20", "Smart TV"), (251, 21, "2027-09-21", "Tablet"), (33, 10, "2027-09-22", "Mobile"), (33, 25, "2027-09-22", "Mobile"), (36, 22, "2027-09-23", "Desktop"), (39, 27, "2027-09-24", "Smart TV"), (42, 28, "2027-09-25", "Tablet"), (45, 32, "2027-09-26", "Mobile"), (48, 33, "2027-09-27", "Desktop"), (51, 11, "2027-09-28", "Desktop"), (54, 13, "2027-09-29", "Desktop"), (57, 23, "2027-09-30", "Desktop"), (60, 24, "2027-10-01", "Desktop"), (63, 26, "2027-10-02", "Smart TV"), (66, 29, "2027-10-03", "Smart TV"), (69, 12, "2027-10-04", "Desktop"), (72, 30, "2027-10-05", "Mobile"), (75, 31, "2027-10-06", "Mobile"), (78, 34, "2027-10-07", "Desktop"), (81, 16, "2027-10-08", "Desktop"), (84, 14, "2027-10-09", "Desktop"), (87, 18, "2027-10-10", "Mobile"), (90, 20, "2027-10-11", "Mobile"), (93, 17, "2027-10-12", "Mobile"), (96, 15, "2027-10-13", "Desktop"), (99, 19, "2027-10-14", "Smart TV"), (102, 21, "2027-10-15", "Tablet"), (102, 28, "2027-10-15", "Tablet"), (105, 10, "2027-10-16", "Mobile"), (108, 22, "2027-10-17", "Desktop"), (111, 25, "2027-10-18", "Mobile"), (114, 27, "2027-10-19", "Smart TV"), (117, 32, "2027-10-20", "Mobile"), (120, 33, "2027-10-21", "Desktop"), (123, 11, "2027-10-22", "Desktop"), (126, 13, "2027-10-23", "Desktop"), (129, 23, "2027-10-24", "Desktop"), (132, 24, "2027-10-25", "Desktop"), (135, 26, "2027-10-26", "Smart TV"), (138, 29, "2027-10-27", "Smart TV"), (141, 12, "2027-10-28", "Desktop"), (144, 30, "2027-10-29", "Mobile"), (147, 31, "2027-10-30", "Mobile"), (150, 34, "2027-10-31", "Desktop"), (153, 16, "2027-11-01", "Desktop"), (156, 14, "2027-11-02", "Desktop"), (159, 18, "2027-11-03", "Mobile"), (162, 20, "2027-11-04", "Mobile"), (165, 17, "2027-11-05", "Tablet"), (168, 15, "2027-11-06", "Desktop"), (171, 19, "2027-11-07", "Smart TV"), (174, 21, "2027-11-08", "Tablet"), (174, 20, "2027-11-08", "Mobile"), (177, 10, "2027-11-09", "Mobile"), (180, 22, "2027-11-10", "Desktop"), (183, 25, "2027-11-11", "Mobile"), (186, 27, "2027-11-12", "Smart TV"), (189, 28, "2027-11-13", "Tablet"), (192, 32, "2027-11-14", "Mobile"), (195, 33, "2027-11-15", "Desktop"), (198, 11, "2027-11-16", "Desktop"), (201, 13, "2027-11-17", "Desktop"), (204, 23, "2027-11-18", "Desktop"), (207, 24, "2027-11-19", "Desktop"), (210, 26, "2027-11-20", "Smart TV"), (213, 29, "2027-11-21", "Smart TV"), (216, 12, "2027-11-22", "Desktop"), (219, 30, "2027-11-23", "Mobile"), (222, 31, "2027-11-24", "Mobile"), (225, 34, "2027-11-25", "Desktop"), (228, 16, "2027-11-26", "Desktop"), (231, 14, "2027-11-27", "Desktop"), (234, 18, "2027-11-28", "Mobile"), (237, 20, "2027-11-29", "Mobile"), (240, 17, "2027-11-30", "Mobile"), (243, 15, "2027-12-01", "Desktop"), (246, 19, "2027-12-01", "Smart TV"), (246, 16, "2027-12-01", "Desktop"), (249, 21, "2026-12-01", "Tablet"), (252, 10, "2026-12-02", "Mobile"), (34, 22, "2026-12-03", "Desktop"), (37, 25, "2026-12-04", "Mobile"), (40, 27, "2026-12-05", "Smart TV"), (43, 28, "2026-12-06", "Tablet"), (46, 32, "2026-12-07", "Mobile"), (49, 33, "2026-12-08", "Desktop"), (52, 11, "2026-12-09", "Desktop"), (55, 13, "2026-12-10", "Desktop"), (58, 23, "2026-12-11", "Desktop"), (61, 24, "2026-12-12", "Desktop"), (64, 26, "2026-12-13", "Smart TV"), (67, 29, "2026-12-14", "Smart TV"), (70, 12, "2026-12-15", "Desktop"), (73, 30, "2026-12-16", "Mobile"), (76, 31, "2026-12-17", "Mobile"), (79, 34, "2026-12-18", "Desktop"), (82, 16, "2026-12-19", "Desktop"), (85, 14, "2026-12-20", "Desktop"), (88, 18, "2026-12-21", "Mobile"), (91, 20, "2026-12-22", "Mobile"), (91, 32, "2026-12-22", "Mobile"), (94, 17, "2026-12-23", "Mobile"), (97, 15, "2026-12-24", "Desktop"), (100, 19, "2026-12-25", "Smart TV"), (103, 21, "2026-12-26", "Tablet"), (106, 10, "2026-12-27", "Mobile"), (109, 22, "2026-12-28", "Desktop"), (112, 25, "2026-12-29", "Mobile"), (115, 27, "2026-12-30", "Smart TV"), (118, 28, "2026-12-31", "Tablet"), (121, 33, "2027-01-01", "Desktop"), (124, 11, "2027-01-02", "Desktop"), (127, 13, "2027-01-03", "Desktop"), (130, 23, "2027-01-04", "Desktop"), (133, 24, "2027-01-05", "Desktop"), (136, 26, "2027-01-06", "Smart TV"), (139, 29, "2027-01-07", "Smart TV"), (142, 12, "2027-01-08", "Desktop"), (145, 30, "2027-01-09", "Mobile"), (148, 31, "2027-01-10", "Mobile"), (151, 34, "2027-01-11", "Desktop"), (154, 16, "2027-01-12", "Desktop"), (157, 14, "2027-01-13", "Tablet"), (160, 18, "2027-01-14", "Mobile"), (163, 20, "2027-01-15", "Mobile"), (163, 17, "2027-01-15", "Mobile"), (166, 15, "2027-01-16", "Desktop"), (169, 19, "2027-01-17", "Smart TV"), (172, 21, "2027-01-18", "Tablet"), (175, 10, "2027-01-19", "Mobile"), (178, 22, "2027-01-20", "Desktop"), (181, 25, "2027-01-21", "Mobile"), (184, 27, "2027-01-22", "Smart TV"), (187, 28, "2027-01-23", "Tablet"), (190, 32, "2027-01-24", "Mobile"), (193, 33, "2027-01-25", "Desktop"), (196, 11, "2027-01-26", "Desktop"), (199, 13, "2027-01-27", "Desktop"), (202, 23, "2027-01-28", "Desktop"), (205, 24, "2027-01-29", "Desktop"), (208, 26, "2027-01-30", "Smart TV"), (211, 29, "2027-01-31", "Smart TV"), (214, 12, "2027-02-01", "Desktop"), (217, 30, "2027-02-02", "Mobile"), (220, 31, "2027-02-03", "Mobile"), (223, 34, "2027-02-04", "Desktop"), (226, 16, "2027-02-05", "Desktop"), (229, 14, "2027-02-06", "Desktop"), (232, 18, "2027-02-07", "Mobile"), (235, 20, "2027-02-08", "Mobile"), (235, 33, "2027-02-08", "Desktop"), (238, 17, "2027-02-09", "Mobile"), (241, 15, "2027-02-10", "Desktop"), (244, 19, "2027-02-11", "Smart TV"), (247, 21, "2027-02-12", "Tablet"), (250, 10, "2027-02-13", "Mobile"), (32, 22, "2027-02-14", "Desktop"), (36, 25, "2027-02-15", "Mobile"), (40, 27, "2027-02-16", "Smart TV"), (44, 28, "2027-02-17", "Tablet"), (48, 32, "2027-02-18", "Mobile"), (52, 33, "2027-02-19", "Desktop"), (56, 11, "2027-02-20", "Desktop"), (60, 13, "2027-02-21", "Desktop"), (64, 23, "2027-02-22", "Desktop"), (68, 24, "2027-02-23", "Desktop"), (72, 26, "2027-02-24", "Smart TV"), (76, 29, "2027-02-25", "Smart TV"), (80, 12, "2027-02-26", "Desktop"), (84, 30, "2027-02-27", "Mobile"), (88, 31, "2027-02-28", "Mobile"), (92, 34, "2027-03-01", "Desktop"), (96, 16, "2027-03-02", "Desktop"), (100, 14, "2027-03-03", "Desktop"), (104, 18, "2027-03-04", "Mobile"), (108, 20, "2027-03-05", "Mobile"), (108, 21, "2027-03-05", "Tablet"), (112, 17, "2027-03-06", "Mobile"), (116, 15, "2027-03-07", "Desktop"), (120, 19, "2027-03-08", "Smart TV"), (124, 10, "2027-03-09", "Mobile"), (128, 22, "2027-03-10", "Desktop"), (132, 25, "2027-03-11", "Mobile"), (136, 27, "2027-03-12", "Smart TV"), (140, 28, "2027-03-13", "Tablet"), (144, 32, "2027-03-14", "Mobile"), (148, 33, "2027-03-15", "Desktop"), (152, 11, "2027-03-16", "Desktop"), (156, 13, "2027-03-17", "Desktop"), (160, 23, "2027-03-18", "Desktop"), (164, 24, "2027-03-19", "Desktop"), (168, 26, "2027-03-20", "Smart TV"), (172, 29, "2027-03-21", "Smart TV"), (176, 12, "2027-03-22", "Desktop"), (180, 30, "2027-03-23", "Mobile"), (184, 31, "2027-03-24", "Mobile"), (188, 34, "2027-03-25", "Desktop"), (192, 16, "2027-03-26", "Desktop"), (196, 14, "2027-03-27", "Tablet"), (200, 18, "2027-03-28", "Mobile"), (204, 20, "2027-03-29", "Mobile"), (208, 17, "2027-03-30", "Mobile"), (212, 15, "2027-03-31", "Desktop"), (212, 32, "2027-03-31", "Mobile"), (216, 19, "2027-04-01", "Smart TV"), (220, 21, "2027-04-02", "Tablet"), (224, 10, "2027-04-03", "Mobile"), (228, 22, "2027-04-04", "Desktop"), (232, 25, "2027-04-05", "Mobile"), (236, 27, "2027-04-06", "Smart TV"), (240, 28, "2027-04-07", "Tablet"), (244, 33, "2027-04-08", "Desktop"), (248, 11, "2027-04-09", "Desktop"), (252, 13, "2027-04-10", "Desktop"), (35, 23, "2027-04-11", "Desktop"), (41, 24, "2027-04-12", "Desktop"), (47, 26, "2027-04-13", "Smart TV"), (53, 29, "2027-04-14", "Smart TV"), (59, 12, "2027-04-15", "Desktop"), (65, 30, "2027-04-16", "Mobile"), (71, 31, "2027-04-17", "Mobile"), (77, 34, "2027-04-18", "Desktop"), (83, 16, "2027-04-19", "Desktop"), (89, 14, "2027-04-20", "Desktop"), (95, 18, "2027-04-21", "Mobile"), (101, 20, "2027-04-22", "Mobile"), (107, 17, "2027-04-23", "Mobile"), (113, 15, "2027-04-24", "Desktop"), (119, 19, "2027-04-25", "Smart TV"), (125, 21, "2027-04-26", "Tablet"), (131, 10, "2027-04-27", "Mobile"), (137, 22, "2027-04-28", "Desktop"), (137, 25, "2027-04-28", "Mobile"), (143, 27, "2027-04-29", "Smart TV"), (149, 28, "2027-04-30", "Tablet"), (155, 32, "2027-05-01", "Mobile"), (161, 33, "2027-05-02", "Desktop"), (167, 11, "2027-05-03", "Desktop"), (173, 13, "2027-05-04", "Desktop"), (179, 23, "2027-05-05", "Desktop"), (185, 24, "2027-05-06", "Desktop"), (191, 26, "2027-05-07", "Smart TV"), (197, 29, "2027-05-08", "Smart TV"), (203, 12, "2027-05-09", "Desktop"), (209, 30, "2027-05-10", "Mobile"), (215, 31, "2027-05-11", "Mobile"), (221, 34, "2027-05-12", "Desktop"), (227, 16, "2027-05-13", "Desktop"), (233, 14, "2027-05-14", "Desktop"), (239, 18, "2027-05-15", "Mobile"), (245, 20, "2027-05-16", "Mobile"), (251, 17, "2027-05-17", "Tablet"), (38, 15, "2027-05-18", "Desktop"), (46, 19, "2027-05-19", "Smart TV"), (54, 21, "2027-05-20", "Tablet"), (62, 10, "2027-05-21", "Mobile"), (70, 22, "2027-05-22", "Desktop"), (78, 25, "2027-05-23", "Mobile"), (86, 27, "2027-05-24", "Smart TV"), (94, 28, "2027-05-25", "Tablet"), (102, 32, "2027-05-26", "Mobile"), (110, 33, "2027-05-27", "Desktop"), (118, 11, "2027-05-28", "Desktop"), (126, 13, "2027-05-29", "Desktop"), (134, 23, "2027-05-30", "Desktop"), (142, 24, "2027-05-31", "Desktop"), (150, 26, "2027-06-01", "Smart TV"), (158, 29, "2027-06-02", "Smart TV")')

    # cur.execute('INSERT INTO page_views (user_id, page_title, view_date) VALUES (32, "Home", "2026-12-01"), (32, "Electronics", "2026-12-01"), (33, "Home", "2026-12-02"), (34, "Smartphones", "2026-12-03"), (35, "Deals", "2026-12-04"), (36, "Monitors & Displays", "2026-12-05"), (36, "Keyboards & Mice", "2026-12-05"), (37, "Gaming", "2026-12-06"), (38, "Wearables", "2026-12-07"), (39, "Tablets & E-Readers", "2026-12-08"), (40, "Search Results", "2026-12-09"), (41, "Cameras & Drones", "2026-12-10"), (42, "Storage & Accessories", "2026-12-11"), (43, "Smart Home", "2026-12-12"), (44, "Cart", "2026-12-13"), (44, "Checkout", "2026-12-13"), (45, "VR & Audio", "2026-12-14"), (46, "Printers & Office", "2026-12-15"), (47, "Account Orders", "2026-12-16"), (48, "Home", "2026-12-17"), (49, "Computers & Laptops", "2026-12-18"), (50, "Deals", "2026-12-19"), (51, "Cameras & Drones", "2026-12-20"), (52, "Electronics", "2026-12-21"), (53, "Home Office Furniture", "2026-12-22"), (54, "Keyboards & Mice", "2026-12-23"), (55, "Tablets & E-Readers", "2026-12-24"), (56, "Smartphones", "2026-12-25"), (56, "Cart", "2026-12-25"), (57, "Computers & Laptops", "2026-12-26"), (58, "VR & Audio", "2026-12-27"), (59, "Gaming", "2026-12-28"), (60, "Wearables", "2026-12-29"), (61, "Tablets & E-Readers", "2026-12-30"), (62, "Storage & Accessories", "2026-12-31"), (63, "Smart Home", "2027-01-01"), (64, "Search Results", "2027-01-02"), (65, "Electronics", "2027-01-03"), (66, "Deals", "2027-01-04"), (67, "Cameras & Drones", "2027-01-05"), (68, "Monitors & Displays", "2027-01-06"), (69, "Wearables", "2027-01-07"), (70, "VR & Audio", "2027-01-08"), (70, "Smart Home", "2027-01-08"), (71, "Printers & Office", "2027-01-09"), (72, "Computers & Laptops", "2027-01-10"), (73, "Storage & Accessories", "2027-01-11"), (74, "Home", "2027-01-12"), (75, "Cameras & Drones", "2027-01-13"), (76, "Deals", "2027-01-14"), (77, "Home Office Furniture", "2027-01-15"), (78, "Keyboards & Mice", "2027-01-16"), (79, "Search Results", "2027-01-17"), (80, "Smartphones", "2027-01-18"), (81, "Electronics", "2027-01-19"), (82, "VR & Audio", "2027-01-20"), (83, "Computers & Laptops", "2027-01-21"), (84, "Gaming", "2027-01-22"), (85, "Tablets & E-Readers", "2027-01-23"), (86, "Wearables", "2027-01-24"), (86, "Cart", "2027-01-24"), (87, "Storage & Accessories", "2027-01-25"), (88, "Tablets & E-Readers", "2027-01-26"), (89, "Deals", "2027-01-27"), (90, "Account Orders", "2027-01-28"), (91, "Smart Home", "2027-01-29"), (92, "Cameras & Drones", "2027-01-30"), (93, "Monitors & Displays", "2027-01-31"), (94, "Computers & Laptops", "2027-02-01"), (95, "Home", "2027-02-02"), (96, "VR & Audio", "2027-02-03"), (97, "Smart Home", "2027-02-04"), (98, "Printers & Office", "2027-02-05"), (99, "Cameras & Drones", "2027-02-06"), (100, "Gaming", "2027-02-07"), (101, "Home Office Furniture", "2027-02-08"), (102, "Keyboards & Mice", "2027-02-09"), (103, "Search Results", "2027-02-10"), (104, "Smartphones", "2027-02-11"), (105, "Deals", "2027-02-12"), (106, "VR & Audio", "2027-02-13"), (106, "Checkout", "2027-02-13"), (107, "Computers & Laptops", "2027-02-14"), (108, "Gaming", "2027-02-15"), (109, "Tablets & E-Readers", "2027-02-16"), (110, "Wearables", "2027-02-17"), (111, "Storage & Accessories", "2027-02-18"), (112, "Electronics", "2027-02-19"), (113, "Smart Home", "2027-02-20"), (114, "Tablets & E-Readers", "2027-02-21"), (115, "Home", "2027-02-22"), (116, "Cameras & Drones", "2027-02-23"), (117, "Monitors & Displays", "2027-02-24"), (118, "Computers & Laptops", "2027-02-25"), (119, "Deals", "2027-02-26"), (120, "VR & Audio", "2027-02-27"), (121, "Smart Home", "2027-02-28"), (122, "Printers & Office", "2027-03-01"), (123, "Cameras & Drones", "2027-03-02"), (124, "Gaming", "2027-03-03"), (125, "Home Office Furniture", "2027-03-04"), (126, "Keyboards & Mice", "2027-03-05"), (126, "Search Results", "2027-03-05"), (127, "Smartphones", "2027-03-06"), (128, "Cart", "2027-03-07"), (129, "VR & Audio", "2027-03-08"), (130, "Computers & Laptops", "2027-03-09"), (131, "Gaming", "2027-03-10"), (132, "Tablets & E-Readers", "2027-03-11"), (133, "Wearables", "2027-03-12"), (134, "Storage & Accessories", "2027-03-13"), (135, "Electronics", "2027-03-14"), (136, "Smart Home", "2027-03-15"), (137, "Tablets & E-Readers", "2027-03-16"), (138, "Deals", "2027-03-17"), (139, "Account Orders", "2027-03-18"), (140, "Cameras & Drones", "2027-03-19"), (141, "Monitors & Displays", "2027-03-20"), (142, "Computers & Laptops", "2027-03-21"), (143, "Home", "2027-03-22"), (144, "VR & Audio", "2027-03-23"), (145, "Smart Home", "2027-03-24"), (146, "Printers & Office", "2027-03-25"), (146, "Storage & Accessories", "2027-03-25"), (147, "Cameras & Drones", "2027-03-26"), (148, "Gaming", "2027-03-27"), (149, "Home Office Furniture", "2027-03-28"), (150, "Keyboards & Mice", "2027-03-29"), (151, "Search Results", "2027-03-30"), (152, "Smartphones", "2027-03-31"), (153, "Deals", "2027-04-01"), (154, "VR & Audio", "2027-04-02"), (155, "Computers & Laptops", "2027-04-03"), (156, "Gaming", "2027-04-04"), (157, "Tablets & E-Readers", "2027-04-05"), (158, "Wearables", "2027-04-06"), (159, "Electronics", "2027-04-07"), (160, "Smart Home", "2027-04-08"), (161, "Tablets & E-Readers", "2027-04-09"), (162, "Cart", "2027-04-10"), (163, "Checkout", "2027-04-11"), (164, "Cameras & Drones", "2027-04-12"), (165, "Monitors & Displays", "2027-04-13"), (166, "Computers & Laptops", "2027-04-14"), (166, "Home", "2027-04-14"), (167, "VR & Audio", "2027-04-15"), (168, "Smart Home", "2027-04-16"), (169, "Printers & Office", "2027-04-17"), (170, "Cameras & Drones", "2027-04-18"), (171, "Gaming", "2027-04-19"), (172, "Home Office Furniture", "2027-04-20"), (173, "Keyboards & Mice", "2027-04-21"), (174, "Search Results", "2027-04-22"), (175, "Smartphones", "2027-04-23"), (176, "Deals", "2027-04-24"), (177, "VR & Audio", "2027-04-25"), (178, "Computers & Laptops", "2027-04-26"), (179, "Gaming", "2027-04-27"), (180, "Tablets & E-Readers", "2027-04-28"), (181, "Wearables", "2027-04-29"), (182, "Storage & Accessories", "2027-04-30"), (183, "Electronics", "2027-05-01"), (184, "Smart Home", "2027-05-02"), (185, "Tablets & E-Readers", "2027-05-03"), (186, "Account Orders", "2027-05-04"), (186, "Home", "2027-05-04"), (187, "Cameras & Drones", "2027-05-05"), (188, "Monitors & Displays", "2027-05-06"), (189, "Computers & Laptops", "2027-05-07"), (190, "Deals", "2027-05-08"), (191, "VR & Audio", "2027-05-09"), (192, "Smart Home", "2027-05-10"), (193, "Printers & Office", "2027-05-11"), (194, "Cameras & Drones", "2027-05-12"), (195, "Gaming", "2027-05-13"), (196, "Home Office Furniture", "2027-05-14"), (197, "Keyboards & Mice", "2027-05-15"), (198, "Search Results", "2027-05-16"), (199, "Smartphones", "2027-05-17"), (200, "Cart", "2027-05-18"), (201, "VR & Audio", "2027-05-19"), (202, "Computers & Laptops", "2027-05-20"), (203, "Gaming", "2027-05-21"), (204, "Tablets & E-Readers", "2027-05-22"), (205, "Wearables", "2027-05-23"), (206, "Storage & Accessories", "2027-05-24"), (206, "Checkout", "2027-05-24"), (207, "Electronics", "2027-05-25"), (208, "Smart Home", "2027-05-26"), (209, "Tablets & E-Readers", "2027-05-27"), (210, "Deals", "2027-05-28"), (211, "Home", "2027-05-29"), (212, "Cameras & Drones", "2027-05-30"), (213, "Monitors & Displays", "2027-05-31"), (214, "Computers & Laptops", "2027-06-01"), (215, "VR & Audio", "2027-06-02"), (216, "Smart Home", "2027-06-03"), (217, "Printers & Office", "2027-06-04"), (218, "Cameras & Drones", "2027-06-05"), (219, "Gaming", "2027-06-06"), (220, "Home Office Furniture", "2027-06-07"), (221, "Keyboards & Mice", "2027-06-08"), (222, "Search Results", "2027-06-09"), (223, "Smartphones", "2027-06-10"), (224, "Deals", "2027-06-11"), (225, "VR & Audio", "2027-06-12"), (226, "Computers & Laptops", "2027-06-13"), (226, "Account Orders", "2027-06-13"), (227, "Gaming", "2027-06-14"), (228, "Tablets & E-Readers", "2027-06-15"), (229, "Wearables", "2027-06-16"), (230, "Storage & Accessories", "2027-06-17"), (231, "Electronics", "2027-06-18"), (232, "Smart Home", "2027-06-19"), (233, "Tablets & E-Readers", "2027-06-20"), (234, "Home", "2027-06-21"), (235, "Cart", "2027-06-22"), (236, "Cameras & Drones", "2027-06-23"), (237, "Monitors & Displays", "2027-06-24"), (238, "Computers & Laptops", "2027-06-25"), (239, "Deals", "2027-06-26"), (240, "VR & Audio", "2027-06-27"), (241, "Smart Home", "2027-06-28"), (242, "Printers & Office", "2027-06-29"), (243, "Cameras & Drones", "2027-06-30"), (244, "Gaming", "2027-07-01"), (245, "Home Office Furniture", "2027-07-02"), (246, "Keyboards & Mice", "2027-07-03"), (246, "Checkout", "2027-07-03"), (247, "Search Results", "2027-07-04"), (248, "Smartphones", "2027-07-05"), (249, "Deals", "2027-07-06"), (250, "VR & Audio", "2027-07-07"), (251, "Computers & Laptops", "2027-07-08"), (252, "Gaming", "2027-07-09"), (32, "Tablets & E-Readers", "2027-07-10"), (35, "Wearables", "2027-07-11"), (38, "Storage & Accessories", "2027-07-12"), (41, "Electronics", "2027-07-13"), (44, "Smart Home", "2027-07-14"), (47, "Tablets & E-Readers", "2027-07-15"), (50, "Home", "2027-07-16"), (53, "Deals", "2027-07-17"), (56, "Computers & Laptops", "2027-07-18"), (59, "VR & Audio", "2027-07-19"), (62, "Smart Home", "2027-07-20"), (65, "Printers & Office", "2027-07-21"), (66, "Account Orders", "2027-07-21"), (68, "VR & Audio", "2027-07-22"), (71, "Smart Home", "2027-07-23"), (74, "Printers & Office", "2027-07-24"), (77, "Cameras & Drones", "2027-07-25"), (80, "Gaming", "2027-07-26"), (83, "Home Office Furniture", "2027-07-27"), (86, "Keyboards & Mice", "2027-07-28"), (89, "Search Results", "2027-07-29"), (92, "Smartphones", "2027-07-30"), (95, "Deals", "2027-07-31"), (98, "VR & Audio", "2027-08-01"), (101, "Computers & Laptops", "2027-08-02"), (104, "Gaming", "2027-08-03"), (107, "Tablets & E-Readers", "2027-08-04"), (110, "Wearables", "2027-08-05"), (113, "Storage & Accessories", "2027-08-06"), (116, "Electronics", "2027-08-07"), (119, "Smart Home", "2027-08-08"), (122, "Tablets & E-Readers", "2027-08-09"), (125, "Deals", "2027-08-10"), (125, "Cart", "2027-08-10"), (128, "Cameras & Drones", "2027-08-11"), (131, "Monitors & Displays", "2027-08-12"), (134, "Computers & Laptops", "2027-08-13"), (137, "Home", "2027-08-14"), (140, "VR & Audio", "2027-08-15"), (143, "Smart Home", "2027-08-16"), (146, "Printers & Office", "2027-08-17"), (149, "Cameras & Drones", "2027-08-18"), (152, "Gaming", "2027-08-19"), (155, "Home Office Furniture", "2027-08-20"), (158, "Keyboards & Mice", "2027-08-21"), (161, "Search Results", "2027-08-22"), (164, "Smartphones", "2027-08-23"), (167, "Deals", "2027-08-24"), (170, "VR & Audio", "2027-08-25"), (173, "Computers & Laptops", "2027-08-26"), (176, "Gaming", "2027-08-27"), (179, "Tablets & E-Readers", "2027-08-28"), (182, "Wearables", "2027-08-29"), (185, "Storage & Accessories", "2027-08-30"), (188, "Electronics", "2027-08-31"), (188, "Checkout", "2027-08-31"), (191, "Tablets & E-Readers", "2027-09-01"), (194, "Deals", "2027-09-02"), (197, "Account Orders", "2027-09-03"), (200, "Cameras & Drones", "2027-09-04"), (203, "Monitors & Displays", "2027-09-05"), (206, "Computers & Laptops", "2027-09-06"), (209, "Home", "2027-09-07"), (212, "VR & Audio", "2027-09-08"), (215, "Smart Home", "2027-09-09"), (218, "Printers & Office", "2027-09-10"), (221, "Cameras & Drones", "2027-09-11"), (224, "Gaming", "2027-09-12"), (227, "Home Office Furniture", "2027-09-13"), (230, "Keyboards & Mice", "2027-09-14"), (233, "Search Results", "2027-09-15"), (236, "Smartphones", "2027-09-16"), (239, "Deals", "2027-09-17"), (242, "VR & Audio", "2027-09-18"), (245, "Computers & Laptops", "2027-09-19"), (248, "Gaming", "2027-09-20"), (251, "Tablets & E-Readers", "2027-09-21"), (33, "Wearables", "2027-09-22"), (33, "Cart", "2027-09-22"), (36, "Storage & Accessories", "2027-09-23"), (39, "Smart Home", "2027-09-24"), (42, "Tablets & E-Readers", "2027-09-25"), (45, "Deals", "2027-09-26"), (48, "Home", "2027-09-27"), (51, "Cameras & Drones", "2027-09-28"), (54, "Monitors & Displays", "2027-09-29"), (57, "Computers & Laptops", "2027-09-30"), (60, "Search Results", "2027-10-01"), (63, "VR & Audio", "2027-10-02"), (66, "Smart Home", "2027-10-03"), (69, "Printers & Office", "2027-10-04"), (72, "Cameras & Drones", "2027-10-05"), (75, "Gaming", "2027-10-06"), (78, "Home Office Furniture", "2027-10-07"), (81, "Keyboards & Mice", "2027-10-08"), (84, "Account Orders", "2027-10-09"), (87, "Smartphones", "2027-10-10"), (90, "Deals", "2027-10-11"), (93, "VR & Audio", "2027-10-12"), (96, "Computers & Laptops", "2027-10-13"), (99, "Gaming", "2027-10-14"), (102, "Tablets & E-Readers", "2027-10-15"), (102, "Checkout", "2027-10-15"), (105, "Wearables", "2027-10-16"), (108, "Storage & Accessories", "2027-10-17"), (111, "Electronics", "2027-10-18"), (114, "Smart Home", "2027-10-19"), (117, "Tablets & E-Readers", "2027-10-20"), (120, "Home", "2027-10-21"), (123, "Cameras & Drones", "2027-10-22"), (126, "Monitors & Displays", "2027-10-23"), (129, "Computers & Laptops", "2027-10-24"), (132, "Search Results", "2027-10-25"), (135, "VR & Audio", "2027-10-26"), (138, "Smart Home", "2027-10-27"), (141, "Printers & Office", "2027-10-28"), (144, "Cameras & Drones", "2027-10-29"), (147, "Gaming", "2027-10-30"), (150, "Home Office Furniture", "2027-10-31"), (153, "Keyboards & Mice", "2027-11-01"), (156, "Deals", "2027-11-02"), (159, "Smartphones", "2027-11-03"), (162, "Cart", "2027-11-04"), (165, "VR & Audio", "2027-11-05"), (168, "Computers & Laptops", "2027-11-06"), (171, "Gaming", "2027-11-07"), (174, "Tablets & E-Readers", "2027-11-08"), (174, "Wearables", "2027-11-08"), (177, "Account Orders", "2027-11-09"), (180, "Storage & Accessories", "2027-11-10"), (183, "Electronics", "2027-11-11"), (186, "Smart Home", "2027-11-12"), (189, "Tablets & E-Readers", "2027-11-13"), (192, "Deals", "2027-11-14"), (195, "Home", "2027-11-15"), (198, "Cameras & Drones", "2027-11-16"), (201, "Monitors & Displays", "2027-11-17"), (204, "Computers & Laptops", "2027-11-18"), (207, "Search Results", "2027-11-19"), (210, "VR & Audio", "2027-11-20"), (213, "Smart Home", "2027-11-21"), (216, "Printers & Office", "2027-11-22"), (219, "Cameras & Drones", "2027-11-23"), (222, "Gaming", "2027-11-24"), (225, "Home Office Furniture", "2027-11-25"), (228, "Keyboards & Mice", "2027-11-26"), (231, "Deals", "2027-11-27"), (234, "Smartphones", "2027-11-28"), (237, "Cart", "2027-11-29"), (240, "VR & Audio", "2027-11-30"), (243, "Computers & Laptops", "2027-12-01"), (246, "Gaming", "2027-12-01"), (246, "Checkout", "2027-12-01"), (249, "Tablets & E-Readers", "2026-12-01"), (252, "Wearables", "2026-12-02"), (34, "Storage & Accessories", "2026-12-03"), (37, "Electronics", "2026-12-04"), (40, "Smart Home", "2026-12-05"), (43, "Tablets & E-Readers", "2026-12-06"), (46, "Deals", "2026-12-07"), (49, "Home", "2026-12-08"), (52, "Cameras & Drones", "2026-12-09"), (55, "Monitors & Displays", "2026-12-10"), (58, "Computers & Laptops", "2026-12-11"), (61, "Search Results", "2026-12-12"), (64, "VR & Audio", "2026-12-13"), (67, "Smart Home", "2026-12-14"), (70, "Printers & Office", "2026-12-15"), (73, "Cameras & Drones", "2026-12-16"), (76, "Gaming", "2026-12-17"), (79, "Home Office Furniture", "2026-12-18"), (82, "Keyboards & Mice", "2026-12-19"), (85, "Account Orders", "2026-12-20"), (88, "Smartphones", "2026-12-21"), (91, "Deals", "2026-12-22"), (91, "Cart", "2026-12-22"), (94, "VR & Audio", "2026-12-23"), (97, "Computers & Laptops", "2026-12-24"), (100, "Gaming", "2026-12-25"), (103, "Tablets & E-Readers", "2026-12-26"), (106, "Wearables", "2026-12-27"), (109, "Storage & Accessories", "2026-12-28"), (112, "Electronics", "2026-12-29"), (115, "Smart Home", "2026-12-30"), (118, "Tablets & E-Readers", "2026-12-31"), (121, "Home", "2027-01-01"), (124, "Cameras & Drones", "2027-01-02"), (127, "Monitors & Displays", "2027-01-03"), (130, "Computers & Laptops", "2027-01-04"), (133, "Search Results", "2027-01-05"), (136, "VR & Audio", "2027-01-06"), (139, "Smart Home", "2027-01-07"), (142, "Printers & Office", "2027-01-08"), (145, "Cameras & Drones", "2027-01-09"), (148, "Gaming", "2027-01-10"), (151, "Home Office Furniture", "2027-01-11"), (154, "Keyboards & Mice", "2027-01-12"), (157, "Deals", "2027-01-13"), (160, "Smartphones", "2027-01-14"), (163, "Checkout", "2027-01-15"), (163, "Cart", "2027-01-15"), (166, "Computers & Laptops", "2027-01-16"), (169, "Gaming", "2027-01-17"), (172, "Tablets & E-Readers", "2027-01-18"), (175, "Wearables", "2027-01-19"), (178, "Storage & Accessories", "2027-01-20"), (181, "Electronics", "2027-01-21"), (184, "Smart Home", "2027-01-22"), (187, "Tablets & E-Readers", "2027-01-23"), (190, "Home", "2027-01-24"), (193, "Account Orders", "2027-01-25"), (196, "Cameras & Drones", "2027-01-26"), (199, "Monitors & Displays", "2027-01-27"), (202, "Computers & Laptops", "2027-01-28"), (205, "Search Results", "2027-01-29"), (208, "VR & Audio", "2027-01-30"), (211, "Smart Home", "2027-01-31"), (214, "Printers & Office", "2027-02-01"), (217, "Cameras & Drones", "2027-02-02"), (220, "Gaming", "2027-02-03"), (223, "Home Office Furniture", "2027-02-04"), (226, "Keyboards & Mice", "2027-02-05"), (229, "Deals", "2027-02-06"), (232, "Smartphones", "2027-02-07"), (235, "Cart", "2027-02-08"), (235, "Checkout", "2027-02-08"), (238, "VR & Audio", "2027-02-09"), (241, "Computers & Laptops", "2027-02-10"), (244, "Gaming", "2027-02-11"), (247, "Tablets & E-Readers", "2027-02-12"), (250, "Wearables", "2027-02-13"), (32, "Storage & Accessories", "2027-02-14"), (36, "Electronics", "2027-02-15"), (40, "Smart Home", "2027-02-16"), (44, "Tablets & E-Readers", "2027-02-17"), (48, "Home", "2027-02-18"), (52, "Deals", "2027-02-19"), (56, "Cameras & Drones", "2027-02-20"), (60, "Monitors & Displays", "2027-02-21"), (64, "Computers & Laptops", "2027-02-22"), (68, "Search Results", "2027-02-23"), (72, "VR & Audio", "2027-02-24"), (76, "Smart Home", "2027-02-25"), (80, "Printers & Office", "2027-02-26"), (84, "Cameras & Drones", "2027-02-27"), (88, "Gaming", "2027-02-28"), (92, "Home Office Furniture", "2027-03-01"), (96, "Keyboards & Mice", "2027-03-02"), (100, "Account Orders", "2027-03-03"), (104, "Smartphones", "2027-03-04"), (108, "Deals", "2027-03-05"), (108, "Cart", "2027-03-05"), (112, "VR & Audio", "2027-03-06"), (116, "Computers & Laptops", "2027-03-07"), (120, "Gaming", "2027-03-08"), (124, "Tablets & E-Readers", "2027-03-09"), (128, "Wearables", "2027-03-10"), (132, "Storage & Accessories", "2027-03-11"), (136, "Electronics", "2027-03-12"), (140, "Smart Home", "2027-03-13"), (144, "Tablets & E-Readers", "2027-03-14"), (148, "Home", "2027-03-15"), (152, "Cameras & Drones", "2027-03-16"), (156, "Monitors & Displays", "2027-03-17"), (160, "Computers & Laptops", "2027-03-18"), (164, "Search Results", "2027-03-19"), (168, "VR & Audio", "2027-03-20"), (172, "Smart Home", "2027-03-21"), (176, "Printers & Office", "2027-03-22"), (180, "Cameras & Drones", "2027-03-23"), (184, "Gaming", "2027-03-24"), (188, "Home Office Furniture", "2027-03-25"), (192, "Keyboards & Mice", "2027-03-26"), (196, "Deals", "2027-03-27"), (200, "Smartphones", "2027-03-28"), (204, "Checkout", "2027-03-29"), (208, "VR & Audio", "2027-03-30"), (212, "Computers & Laptops", "2027-03-31"), (212, "Cart", "2027-03-31"), (216, "Gaming", "2027-04-01"), (220, "Tablets & E-Readers", "2027-04-02"), (224, "Wearables", "2027-04-03"), (228, "Storage & Accessories", "2027-04-04"), (232, "Electronics", "2027-04-05"), (236, "Smart Home", "2027-04-06"), (240, "Tablets & E-Readers", "2027-04-07"), (244, "Account Orders", "2027-04-08"), (248, "Cameras & Drones", "2027-04-09"), (252, "Monitors & Displays", "2027-04-10"), (35, "Computers & Laptops", "2027-04-11"), (41, "Home", "2027-04-12"), (47, "VR & Audio", "2027-04-13"), (53, "Smart Home", "2027-04-14"), (59, "Printers & Office", "2027-04-15"), (65, "Cameras & Drones", "2027-04-16"), (71, "Gaming", "2027-04-17"), (77, "Home Office Furniture", "2027-04-18"), (83, "Keyboards & Mice", "2027-04-19"), (89, "Search Results", "2027-04-20"), (95, "Smartphones", "2027-04-21"), (101, "Deals", "2027-04-22"), (107, "VR & Audio", "2027-04-23"), (113, "Computers & Laptops", "2027-04-24"), (119, "Gaming", "2027-04-25"), (125, "Tablets & E-Readers", "2027-04-26"), (131, "Wearables", "2027-04-27"), (137, "Storage & Accessories", "2027-04-28"), (137, "Cart", "2027-04-28"), (143, "Smart Home", "2027-04-29"), (149, "Tablets & E-Readers", "2027-04-30"), (155, "Deals", "2027-05-01"), (161, "Home", "2027-05-02"), (167, "Cameras & Drones", "2027-05-03"), (173, "Monitors & Displays", "2027-05-04"), (179, "Computers & Laptops", "2027-05-05"), (185, "Search Results", "2027-05-06"), (191, "VR & Audio", "2027-05-07"), (197, "Smart Home", "2027-05-08"), (203, "Printers & Office", "2027-05-09"), (209, "Cameras & Drones", "2027-05-10"), (215, "Gaming", "2027-05-11"), (221, "Home Office Furniture", "2027-05-12"), (227, "Keyboards & Mice", "2027-05-13"), (233, "Account Orders", "2027-05-14"), (239, "Smartphones", "2027-05-15"), (245, "Deals", "2027-05-16"), (251, "VR & Audio", "2027-05-17"), (38, "Computers & Laptops", "2027-05-18"), (46, "Gaming", "2027-05-19"), (54, "Tablets & E-Readers", "2027-05-20"), (62, "Wearables", "2027-05-21"), (70, "Storage & Accessories", "2027-05-22"), (78, "Electronics", "2027-05-23"), (86, "Smart Home", "2027-05-24"), (94, "Tablets & E-Readers", "2027-05-25"), (102, "Checkout", "2027-05-26"), (110, "Home", "2027-05-27"), (118, "Cameras & Drones", "2027-05-28"), (126, "Monitors & Displays", "2027-05-29"), (134, "Computers & Laptops", "2027-05-30"), (142, "Search Results", "2027-05-31"), (150, "VR & Audio", "2027-06-01"), (158, "Smart Home", "2027-06-02")')

    # cur.execute('INSERT INTO cart_actions (user_id, product_id, action, action_date, device_category) VALUES (32, 10, "add", "2026-11-01", "Mobile"), (33, 11, "checkout", "2026-11-01", "Desktop"), (34, 12, "add", "2026-11-02", "Tablet"), (35, 13, "add", "2026-11-02", "Desktop"), (36, 14, "checkout", "2026-11-03", "Mobile"), (37, 15, "add", "2026-11-03", "Desktop"), (38, 16, "add", "2026-11-04", "Mobile"), (39, 17, "checkout", "2026-11-04", "Tablet"), (40, 18, "add", "2026-11-05", "Mobile"), (41, 19, "add", "2026-11-05", "Smart TV"), (42, 20, "checkout", "2026-11-06", "Mobile"), (43, 21, "add", "2026-11-06", "Tablet"), (44, 22, "add", "2026-11-07", "Desktop"), (45, 23, "checkout", "2026-11-07", "Desktop"), (46, 24, "add", "2026-11-08", "Desktop"), (47, 25, "add", "2026-11-08", "Mobile"), (48, 26, "checkout", "2026-11-09", "Smart TV"), (49, 27, "add", "2026-11-09", "Smart TV"), (50, 28, "add", "2026-11-10", "Tablet"), (51, 29, "checkout", "2026-11-10", "Smart TV"), (52, 30, "add", "2026-11-11", "Mobile"), (53, 31, "add", "2026-11-11", "Tablet"), (54, 32, "checkout", "2026-11-12", "Mobile"), (55, 33, "add", "2026-11-12", "Desktop"), (56, 34, "add", "2026-11-13", "Desktop"), (57, 10, "checkout", "2026-11-13", "Mobile"), (58, 11, "add", "2026-11-14", "Tablet"), (59, 12, "add", "2026-11-14", "Desktop"), (60, 13, "checkout", "2026-11-15", "Desktop"), (61, 14, "add", "2026-11-15", "Mobile"), (62, 15, "add", "2026-11-16", "Desktop"), (63, 16, "checkout", "2026-11-16", "Mobile"), (64, 17, "add", "2026-11-17", "Tablet"), (65, 18, "add", "2026-11-17", "Mobile"), (66, 19, "checkout", "2026-11-18", "Smart TV"), (67, 20, "add", "2026-11-18", "Mobile"), (68, 21, "add", "2026-11-19", "Tablet"), (69, 22, "checkout", "2026-11-19", "Desktop"), (70, 23, "add", "2026-11-20", "Desktop"), (71, 24, "add", "2026-11-20", "Desktop"), (72, 25, "checkout", "2026-11-21", "Mobile"), (73, 26, "add", "2026-11-21", "Smart TV"), (74, 27, "add", "2026-11-22", "Smart TV"), (75, 28, "checkout", "2026-11-22", "Tablet"), (76, 29, "add", "2026-11-23", "Smart TV"), (77, 30, "add", "2026-11-23", "Mobile"), (78, 31, "checkout", "2026-11-24", "Tablet"), (79, 32, "add", "2026-11-24", "Mobile"), (80, 33, "add", "2026-11-25", "Desktop"), (81, 34, "checkout", "2026-11-25", "Desktop"), (82, 10, "add", "2026-11-26", "Mobile"), (83, 11, "add", "2026-11-26", "Tablet"), (84, 12, "checkout", "2026-11-27", "Desktop"), (85, 13, "add", "2026-11-27", "Desktop"), (86, 14, "add", "2026-11-28", "Mobile"), (87, 15, "checkout", "2026-11-28", "Desktop"), (88, 16, "add", "2026-11-29", "Mobile"), (89, 17, "add", "2026-11-29", "Tablet"), (90, 18, "checkout", "2026-11-30", "Mobile"), (91, 19, "add", "2026-11-30", "Smart TV"), (92, 20, "add", "2026-12-01", "Mobile"), (93, 21, "checkout", "2026-12-01", "Tablet"), (94, 22, "add", "2026-12-02", "Desktop"), (95, 23, "add", "2026-12-02", "Desktop"), (96, 24, "checkout", "2026-12-03", "Desktop"), (97, 25, "add", "2026-12-03", "Mobile"), (98, 26, "add", "2026-12-04", "Smart TV"), (99, 27, "checkout", "2026-12-04", "Smart TV"), (100, 28, "add", "2026-12-05", "Tablet"), (101, 29, "add", "2026-12-05", "Smart TV"), (102, 30, "checkout", "2026-12-06", "Mobile"), (103, 31, "add", "2026-12-06", "Tablet"), (104, 32, "add", "2026-12-07", "Mobile"), (105, 33, "checkout", "2026-12-07", "Desktop"), (106, 34, "add", "2026-12-08", "Desktop"), (107, 10, "add", "2026-12-08", "Mobile"), (108, 11, "checkout", "2026-12-09", "Tablet"), (109, 12, "add", "2026-12-09", "Desktop"), (110, 13, "add", "2026-12-10", "Desktop"), (111, 14, "checkout", "2026-12-10", "Mobile"), (112, 15, "add", "2026-12-11", "Desktop"), (113, 16, "add", "2026-12-11", "Mobile"), (114, 17, "checkout", "2026-12-12", "Tablet"), (115, 18, "add", "2026-12-12", "Mobile"), (116, 19, "add", "2026-12-13", "Smart TV"), (117, 20, "checkout", "2026-12-13", "Mobile"), (118, 21, "add", "2026-12-14", "Tablet"), (119, 22, "add", "2026-12-14", "Desktop"), (120, 23, "checkout", "2026-12-15", "Desktop"), (121, 24, "add", "2026-12-15", "Desktop"), (122, 25, "add", "2026-12-16", "Mobile"), (123, 26, "checkout", "2026-12-16", "Smart TV"), (124, 27, "add", "2026-12-17", "Smart TV"), (125, 28, "add", "2026-12-17", "Tablet"), (126, 29, "checkout", "2026-12-18", "Smart TV"), (127, 30, "add", "2026-12-18", "Mobile"), (128, 31, "add", "2026-12-19", "Tablet"), (129, 32, "checkout", "2026-12-19", "Mobile"), (130, 33, "add", "2026-12-20", "Desktop"), (131, 34, "add", "2026-12-20", "Desktop"), (132, 10, "checkout", "2026-12-21", "Mobile"), (133, 11, "add", "2026-12-21", "Tablet"), (134, 12, "add", "2026-12-22", "Desktop"), (135, 13, "checkout", "2026-12-22", "Desktop"), (136, 14, "add", "2026-12-23", "Mobile"), (137, 15, "add", "2026-12-23", "Desktop"), (138, 16, "checkout", "2026-12-24", "Mobile"), (139, 17, "add", "2026-12-24", "Tablet"), (140, 18, "add", "2026-12-25", "Mobile"), (141, 19, "checkout", "2026-12-25", "Smart TV"), (142, 20, "add", "2026-12-26", "Mobile"), (143, 21, "add", "2026-12-26", "Tablet"), (144, 22, "checkout", "2026-12-27", "Desktop"), (145, 23, "add", "2026-12-27", "Desktop"), (146, 24, "add", "2026-12-28", "Desktop"), (147, 25, "checkout", "2026-12-28", "Mobile"), (148, 26, "add", "2026-12-29", "Smart TV"), (149, 27, "add", "2026-12-29", "Smart TV"), (150, 28, "checkout", "2026-12-30", "Tablet"), (151, 29, "add", "2026-12-30", "Smart TV"), (152, 30, "add", "2026-12-31", "Mobile"), (153, 31, "checkout", "2026-12-31", "Tablet"), (154, 32, "add", "2027-01-01", "Mobile"), (155, 33, "add", "2027-01-01", "Desktop"), (156, 34, "checkout", "2027-01-02", "Desktop"), (157, 10, "add", "2027-01-02", "Mobile"), (158, 11, "add", "2027-01-03", "Tablet"), (159, 12, "checkout", "2027-01-03", "Desktop"), (160, 13, "add", "2027-01-04", "Desktop"), (161, 14, "add", "2027-01-04", "Mobile"), (162, 15, "checkout", "2027-01-05", "Desktop"), (163, 16, "add", "2027-01-05", "Mobile"), (164, 17, "add", "2027-01-06", "Tablet"), (165, 18, "checkout", "2027-01-06", "Mobile"), (166, 19, "add", "2027-01-07", "Smart TV"), (167, 20, "add", "2027-01-07", "Mobile"), (168, 21, "checkout", "2027-01-08", "Tablet"), (169, 22, "add", "2027-01-08", "Desktop"), (170, 23, "add", "2027-01-09", "Desktop"), (171, 24, "checkout", "2027-01-09", "Desktop"), (172, 25, "add", "2027-01-10", "Mobile"), (173, 26, "add", "2027-01-10", "Smart TV"), (174, 27, "checkout", "2027-01-11", "Smart TV"), (175, 28, "add", "2027-01-11", "Tablet"), (176, 29, "add", "2027-01-12", "Smart TV"), (177, 30, "checkout", "2027-01-12", "Mobile"), (178, 31, "add", "2027-01-13", "Tablet"), (179, 32, "add", "2027-01-13", "Mobile"), (180, 33, "checkout", "2027-01-14", "Desktop"), (181, 34, "add", "2027-01-14", "Desktop"), (182, 10, "add", "2027-01-15", "Mobile"), (183, 11, "checkout", "2027-01-15", "Tablet"), (184, 12, "add", "2027-01-16", "Desktop"), (185, 13, "add", "2027-01-16", "Desktop"), (186, 14, "checkout", "2027-01-17", "Mobile"), (187, 15, "add", "2027-01-17", "Desktop"), (188, 16, "add", "2027-01-18", "Mobile"), (189, 17, "checkout", "2027-01-18", "Tablet"), (190, 18, "add", "2027-01-19", "Mobile"), (191, 19, "add", "2027-01-19", "Smart TV"), (192, 20, "checkout", "2027-01-20", "Mobile"), (193, 21, "add", "2027-01-20", "Tablet"), (194, 22, "add", "2027-01-21", "Desktop"), (195, 23, "checkout", "2027-01-21", "Desktop"), (196, 24, "add", "2027-01-22", "Desktop"), (197, 25, "add", "2027-01-22", "Mobile"), (198, 26, "checkout", "2027-01-23", "Smart TV"), (199, 27, "add", "2027-01-23", "Smart TV"), (200, 28, "add", "2027-01-24", "Tablet"), (201, 29, "checkout", "2027-01-24", "Smart TV"), (202, 30, "add", "2027-01-25", "Mobile"), (203, 31, "add", "2027-01-25", "Tablet"), (204, 32, "checkout", "2027-01-26", "Mobile"), (205, 33, "add", "2027-01-26", "Desktop"), (206, 34, "add", "2027-01-27", "Desktop"), (207, 10, "checkout", "2027-01-27", "Mobile"), (208, 11, "add", "2027-01-28", "Tablet"), (209, 12, "add", "2027-01-28", "Desktop"), (210, 13, "checkout", "2027-01-29", "Desktop"), (211, 14, "add", "2027-01-29", "Mobile"), (212, 15, "add", "2027-01-30", "Desktop"), (213, 16, "checkout", "2027-01-30", "Mobile"), (214, 17, "add", "2027-01-31", "Tablet"), (215, 18, "add", "2027-02-01", "Mobile"), (216, 19, "checkout", "2027-02-01", "Smart TV"), (217, 20, "add", "2027-02-02", "Mobile"), (218, 21, "add", "2027-02-02", "Tablet"), (219, 22, "checkout", "2027-02-03", "Desktop"), (220, 23, "add", "2027-02-03", "Desktop"), (221, 24, "add", "2027-02-04", "Desktop"), (222, 25, "checkout", "2027-02-04", "Mobile"), (223, 26, "add", "2027-02-05", "Smart TV"), (224, 27, "add", "2027-02-05", "Smart TV"), (225, 28, "checkout", "2027-02-06", "Tablet"), (226, 29, "add", "2027-02-06", "Smart TV"), (227, 30, "add", "2027-02-07", "Mobile"), (228, 31, "checkout", "2027-02-07", "Tablet"), (229, 32, "add", "2027-02-08", "Mobile"), (230, 33, "add", "2027-02-08", "Desktop"), (231, 34, "checkout", "2027-02-09", "Desktop"), (232, 10, "add", "2027-02-09", "Mobile"), (233, 11, "add", "2027-02-10", "Tablet"), (234, 12, "checkout", "2027-02-10", "Desktop"), (235, 13, "add", "2027-02-11", "Desktop"), (236, 14, "add", "2027-02-11", "Mobile"), (237, 15, "checkout", "2027-02-12", "Desktop"), (238, 16, "add", "2027-02-12", "Mobile"), (239, 17, "add", "2027-02-13", "Tablet"), (240, 18, "checkout", "2027-02-13", "Mobile"), (241, 19, "add", "2027-02-14", "Smart TV"), (242, 20, "add", "2027-02-14", "Mobile"), (243, 21, "checkout", "2027-02-15", "Tablet"), (244, 22, "add", "2027-02-15", "Desktop"), (245, 23, "add", "2027-02-16", "Desktop"), (246, 24, "checkout", "2027-02-16", "Desktop"), (247, 25, "add", "2027-02-17", "Mobile"), (248, 26, "add", "2027-02-17", "Smart TV"), (249, 27, "checkout", "2027-02-18", "Smart TV"), (250, 28, "add", "2027-02-18", "Tablet"), (251, 29, "add", "2027-02-19", "Smart TV"), (252, 30, "checkout", "2027-02-19", "Mobile"), (32, 31, "add", "2027-02-20", "Tablet"), (33, 32, "add", "2027-02-20", "Mobile"), (34, 33, "checkout", "2027-02-21", "Desktop"), (35, 34, "add", "2027-02-21", "Desktop"), (36, 10, "add", "2027-02-22", "Mobile"), (37, 11, "checkout", "2027-02-22", "Tablet"), (38, 12, "add", "2027-02-23", "Desktop"), (39, 13, "add", "2027-02-23", "Desktop"), (40, 14, "checkout", "2027-02-24", "Mobile"), (41, 15, "add", "2027-02-24", "Desktop"), (42, 16, "add", "2027-02-25", "Mobile"), (43, 17, "checkout", "2027-02-25", "Tablet"), (44, 18, "add", "2027-02-26", "Mobile"), (45, 19, "add", "2027-02-26", "Smart TV"), (46, 20, "checkout", "2027-02-27", "Mobile"), (47, 21, "add", "2027-02-27", "Tablet"), (48, 22, "add", "2027-02-28", "Desktop"), (49, 23, "checkout", "2027-02-28", "Desktop"), (50, 24, "add", "2027-03-01", "Desktop"), (51, 25, "add", "2027-03-01", "Mobile"), (52, 26, "checkout", "2027-03-02", "Smart TV"), (53, 27, "add", "2027-03-02", "Smart TV"), (54, 28, "add", "2027-03-03", "Tablet"), (55, 29, "checkout", "2027-03-03", "Smart TV"), (56, 30, "add", "2027-03-04", "Mobile"), (57, 31, "add", "2027-03-04", "Tablet"), (58, 32, "checkout", "2027-03-05", "Mobile"), (59, 33, "add", "2027-03-05", "Desktop"), (60, 34, "add", "2027-03-06", "Desktop"), (61, 10, "checkout", "2027-03-06", "Mobile"), (62, 11, "add", "2027-03-07", "Tablet"), (63, 12, "add", "2027-03-07", "Desktop"), (64, 13, "checkout", "2027-03-08", "Desktop"), (65, 14, "add", "2027-03-08", "Mobile"), (66, 15, "add", "2027-03-09", "Desktop"), (67, 16, "checkout", "2027-03-09", "Mobile"), (68, 17, "add", "2027-03-10", "Tablet"), (69, 18, "add", "2027-03-10", "Mobile"), (70, 19, "checkout", "2027-03-11", "Smart TV"), (71, 20, "add", "2027-03-11", "Mobile"), (72, 21, "add", "2027-03-12", "Tablet"), (73, 22, "checkout", "2027-03-12", "Desktop"), (74, 23, "add", "2027-03-13", "Desktop"), (75, 24, "add", "2027-03-13", "Desktop"), (76, 25, "checkout", "2027-03-14", "Mobile"), (77, 26, "add", "2027-03-14", "Smart TV"), (78, 27, "add", "2027-03-15", "Smart TV"), (79, 28, "checkout", "2027-03-15", "Tablet"), (80, 29, "add", "2027-03-16", "Smart TV"), (81, 30, "add", "2027-03-16", "Mobile"), (82, 31, "checkout", "2027-03-17", "Tablet"), (83, 32, "add", "2027-03-17", "Mobile"), (84, 33, "add", "2027-03-18", "Desktop"), (85, 34, "checkout", "2027-03-18", "Desktop"), (86, 10, "add", "2027-03-19", "Mobile"), (87, 11, "add", "2027-03-19", "Tablet"), (88, 12, "checkout", "2027-03-20", "Desktop"), (89, 13, "add", "2027-03-20", "Desktop"), (90, 14, "add", "2027-03-21", "Mobile"), (91, 15, "checkout", "2027-03-21", "Desktop"), (92, 16, "add", "2027-03-22", "Mobile"), (93, 17, "add", "2027-03-22", "Tablet"), (94, 18, "checkout", "2027-03-23", "Mobile"), (95, 19, "add", "2027-03-23", "Smart TV"), (96, 20, "add", "2027-03-24", "Mobile"), (97, 21, "checkout", "2027-03-24", "Tablet"), (98, 22, "add", "2027-03-25", "Desktop"), (99, 23, "add", "2027-03-25", "Desktop"), (100, 24, "checkout", "2027-03-26", "Desktop"), (101, 25, "add", "2027-03-26", "Mobile"), (102, 26, "add", "2027-03-27", "Smart TV"), (103, 27, "checkout", "2027-03-27", "Smart TV"), (104, 28, "add", "2027-03-28", "Tablet"), (105, 29, "add", "2027-03-28", "Smart TV"), (106, 30, "checkout", "2027-03-29", "Mobile"), (107, 31, "add", "2027-03-29", "Tablet"), (108, 32, "add", "2027-03-30", "Mobile"), (109, 33, "checkout", "2027-03-30", "Desktop"), (110, 34, "add", "2027-03-31", "Desktop"), (111, 10, "add", "2027-04-01", "Mobile"), (112, 11, "checkout", "2027-04-01", "Tablet"), (113, 12, "add", "2027-04-02", "Desktop"), (114, 13, "add", "2027-04-02", "Desktop"), (115, 14, "checkout", "2027-04-03", "Mobile"), (116, 15, "add", "2027-04-03", "Desktop"), (117, 16, "add", "2027-04-04", "Mobile"), (118, 17, "checkout", "2027-04-04", "Tablet"), (119, 18, "add", "2027-04-05", "Mobile"), (120, 19, "add", "2027-04-05", "Smart TV"), (121, 20, "checkout", "2027-04-06", "Mobile"), (122, 21, "add", "2027-04-06", "Tablet"), (123, 22, "add", "2027-04-07", "Desktop"), (124, 23, "checkout", "2027-04-07", "Desktop"), (125, 24, "add", "2027-04-08", "Desktop"), (126, 25, "add", "2027-04-08", "Mobile"), (127, 26, "checkout", "2027-04-09", "Smart TV"), (128, 27, "add", "2027-04-09", "Smart TV"), (129, 28, "add", "2027-04-10", "Tablet"), (130, 29, "checkout", "2027-04-10", "Smart TV"), (131, 30, "add", "2027-04-11", "Mobile"), (132, 31, "add", "2027-04-11", "Tablet"), (133, 32, "checkout", "2027-04-12", "Mobile"), (134, 33, "add", "2027-04-12", "Desktop"), (135, 34, "add", "2027-04-13", "Desktop"), (136, 10, "checkout", "2027-04-13", "Mobile"), (137, 11, "add", "2027-04-14", "Tablet"), (138, 12, "add", "2027-04-14", "Desktop"), (139, 13, "checkout", "2027-04-15", "Desktop"), (140, 14, "add", "2027-04-15", "Mobile"), (141, 15, "add", "2027-04-16", "Desktop"), (142, 16, "checkout", "2027-04-16", "Mobile"), (143, 17, "add", "2027-04-17", "Tablet"), (144, 18, "add", "2027-04-17", "Mobile"), (145, 19, "checkout", "2027-04-18", "Smart TV"), (146, 20, "add", "2027-04-18", "Mobile"), (147, 21, "add", "2027-04-19", "Tablet"), (148, 22, "checkout", "2027-04-19", "Desktop"), (149, 23, "add", "2027-04-20", "Desktop"), (150, 24, "add", "2027-04-20", "Desktop"), (151, 25, "checkout", "2027-04-21", "Mobile"), (152, 26, "add", "2027-04-21", "Smart TV"), (153, 27, "add", "2027-04-22", "Smart TV"), (154, 28, "checkout", "2027-04-22", "Tablet"), (155, 29, "add", "2027-04-23", "Smart TV"), (156, 30, "add", "2027-04-23", "Mobile"), (157, 31, "checkout", "2027-04-24", "Tablet"), (158, 32, "add", "2027-04-24", "Mobile"), (159, 33, "add", "2027-04-25", "Desktop"), (160, 34, "checkout", "2027-04-25", "Desktop"), (161, 10, "add", "2027-04-26", "Mobile"), (162, 11, "add", "2027-04-26", "Tablet"), (163, 12, "checkout", "2027-04-27", "Desktop"), (164, 13, "add", "2027-04-27", "Desktop"), (165, 14, "add", "2027-04-28", "Mobile"), (166, 15, "checkout", "2027-04-28", "Desktop"), (167, 16, "add", "2027-04-29", "Mobile"), (168, 17, "add", "2027-04-29", "Tablet"), (169, 18, "checkout", "2027-04-30", "Mobile"), (170, 19, "add", "2027-05-01", "Smart TV"), (171, 20, "add", "2027-05-01", "Mobile"), (172, 21, "checkout", "2027-05-02", "Tablet"), (173, 22, "add", "2027-05-02", "Desktop"), (174, 23, "add", "2027-05-03", "Desktop"), (175, 24, "checkout", "2027-05-03", "Desktop"), (176, 25, "add", "2027-05-04", "Mobile"), (177, 26, "add", "2027-05-04", "Smart TV"), (178, 27, "checkout", "2027-05-05", "Smart TV"), (179, 28, "add", "2027-05-05", "Tablet"), (180, 29, "add", "2027-05-06", "Smart TV"), (181, 30, "checkout", "2027-05-06", "Mobile"), (182, 31, "add", "2027-05-07", "Tablet"), (183, 32, "add", "2027-05-07", "Mobile"), (184, 33, "checkout", "2027-05-08", "Desktop"), (185, 34, "add", "2027-05-08", "Desktop"), (186, 10, "add", "2027-05-09", "Mobile"), (187, 11, "checkout", "2027-05-09", "Tablet"), (188, 12, "add", "2027-05-10", "Desktop"), (189, 13, "add", "2027-05-10", "Desktop"), (190, 14, "checkout", "2027-05-11", "Mobile"), (191, 15, "add", "2027-05-11", "Desktop"), (192, 16, "add", "2027-05-12", "Mobile"), (193, 17, "checkout", "2027-05-12", "Tablet"), (194, 18, "add", "2027-05-13", "Mobile"), (195, 19, "add", "2027-05-13", "Smart TV"), (196, 20, "checkout", "2027-05-14", "Mobile"), (197, 21, "add", "2027-05-14", "Tablet"), (198, 22, "add", "2027-05-15", "Desktop"), (199, 23, "checkout", "2027-05-15", "Desktop"), (200, 24, "add", "2027-05-16", "Desktop"), (201, 25, "add", "2027-05-16", "Mobile"), (202, 26, "checkout", "2027-05-17", "Smart TV"), (203, 27, "add", "2027-05-17", "Smart TV"), (204, 28, "add", "2027-05-18", "Tablet"), (205, 29, "checkout", "2027-05-18", "Smart TV"), (206, 30, "add", "2027-05-19", "Mobile"), (207, 31, "add", "2027-05-19", "Tablet"), (208, 32, "checkout", "2027-05-20", "Mobile"), (209, 33, "add", "2027-05-20", "Desktop"), (210, 34, "add", "2027-05-21", "Desktop"), (211, 10, "checkout", "2027-05-21", "Mobile"), (212, 11, "add", "2027-05-22", "Tablet"), (213, 12, "add", "2027-05-22", "Desktop"), (214, 13, "checkout", "2027-05-23", "Desktop"), (215, 14, "add", "2027-05-23", "Mobile"), (216, 15, "add", "2027-05-24", "Desktop"), (217, 16, "checkout", "2027-05-24", "Mobile"), (218, 17, "add", "2027-05-25", "Tablet"), (219, 18, "add", "2027-05-25", "Mobile"), (220, 19, "checkout", "2027-05-26", "Smart TV"), (221, 20, "add", "2027-05-26", "Mobile"), (222, 21, "add", "2027-05-27", "Tablet"), (223, 22, "checkout", "2027-05-27", "Desktop"), (224, 23, "add", "2027-05-28", "Desktop"), (225, 24, "add", "2027-05-28", "Desktop"), (226, 25, "checkout", "2027-05-29", "Mobile"), (227, 26, "add", "2027-05-29", "Smart TV"), (228, 27, "add", "2027-05-30", "Smart TV"), (229, 28, "checkout", "2027-05-30", "Tablet"), (230, 29, "add", "2027-05-31", "Smart TV"), (231, 30, "add", "2027-06-01", "Mobile"), (232, 31, "checkout", "2027-06-01", "Tablet"), (233, 32, "add", "2027-06-02", "Mobile"), (234, 33, "add", "2027-06-02", "Desktop"), (235, 34, "checkout", "2027-06-03", "Desktop"), (236, 10, "add", "2027-06-03", "Mobile"), (237, 11, "add", "2027-06-04", "Tablet"), (238, 12, "checkout", "2027-06-04", "Desktop"), (239, 13, "add", "2027-06-05", "Desktop"), (240, 14, "add", "2027-06-05", "Mobile"), (241, 15, "checkout", "2027-06-06", "Desktop"), (242, 16, "add", "2027-06-06", "Mobile"), (243, 17, "add", "2027-06-07", "Tablet"), (244, 18, "checkout", "2027-06-07", "Mobile"), (245, 19, "add", "2027-06-08", "Smart TV"), (246, 20, "add", "2027-06-08", "Mobile"), (247, 21, "checkout", "2027-06-09", "Tablet"), (248, 22, "add", "2027-06-09", "Desktop"), (249, 23, "add", "2027-06-10", "Desktop"), (250, 24, "checkout", "2027-06-10", "Desktop"), (251, 25, "add", "2027-06-11", "Mobile"), (252, 26, "add", "2027-06-11", "Smart TV"), (32, 27, "checkout", "2027-06-12", "Smart TV"), (33, 28, "add", "2027-06-12", "Tablet"), (34, 29, "add", "2027-06-13", "Smart TV"), (35, 30, "checkout", "2027-06-13", "Mobile"), (36, 31, "add", "2027-06-14", "Tablet"), (37, 32, "add", "2027-06-14", "Mobile"), (38, 33, "checkout", "2027-06-15", "Desktop"), (39, 34, "add", "2027-06-15", "Desktop"), (40, 10, "add", "2027-06-16", "Mobile"), (41, 11, "checkout", "2027-06-16", "Tablet"), (42, 12, "add", "2027-06-17", "Desktop"), (43, 13, "add", "2027-06-17", "Desktop"), (44, 14, "checkout", "2027-06-18", "Mobile"), (45, 15, "add", "2027-06-18", "Desktop"), (46, 16, "add", "2027-06-19", "Mobile"), (47, 17, "checkout", "2027-06-19", "Tablet"), (48, 18, "add", "2027-06-20", "Mobile"), (49, 19, "add", "2027-06-20", "Smart TV"), (50, 20, "checkout", "2027-06-21", "Mobile"), (51, 21, "add", "2027-06-21", "Tablet"), (52, 22, "add", "2027-06-22", "Desktop"), (53, 23, "checkout", "2027-06-22", "Desktop"), (54, 24, "add", "2027-06-23", "Desktop"), (55, 25, "add", "2027-06-23", "Mobile"), (56, 26, "checkout", "2027-06-24", "Smart TV"), (57, 27, "add", "2027-06-24", "Smart TV"), (58, 28, "add", "2027-06-25", "Tablet"), (59, 29, "checkout", "2027-06-25", "Smart TV"), (60, 30, "add", "2027-06-26", "Mobile"), (61, 31, "add", "2027-06-26", "Tablet"), (62, 32, "checkout", "2027-06-27", "Mobile"), (63, 33, "add", "2027-06-27", "Desktop"), (64, 34, "add", "2027-06-28", "Desktop"), (65, 10, "checkout", "2027-06-28", "Mobile"), (66, 11, "add", "2027-06-29", "Tablet"), (67, 12, "add", "2027-06-29", "Desktop"), (68, 13, "checkout", "2027-06-30", "Desktop"), (69, 14, "add", "2027-07-01", "Mobile"), (70, 15, "add", "2027-07-01", "Desktop"), (71, 16, "checkout", "2027-07-02", "Mobile"), (72, 17, "add", "2027-07-02", "Tablet"), (73, 18, "add", "2027-07-03", "Mobile"), (74, 19, "checkout", "2027-07-03", "Smart TV"), (75, 20, "add", "2027-07-04", "Mobile"), (76, 21, "add", "2027-07-04", "Tablet"), (77, 22, "checkout", "2027-07-05", "Desktop"), (78, 23, "add", "2027-07-05", "Desktop"), (79, 24, "add", "2027-07-06", "Desktop"), (80, 25, "checkout", "2027-07-06", "Mobile"), (81, 26, "add", "2027-07-07", "Smart TV"), (82, 27, "add", "2027-07-07", "Smart TV"), (83, 28, "checkout", "2027-07-08", "Tablet"), (84, 29, "add", "2027-07-08", "Smart TV"), (85, 30, "add", "2027-07-09", "Mobile"), (86, 31, "checkout", "2027-07-09", "Tablet"), (87, 32, "add", "2027-07-10", "Mobile"), (88, 33, "add", "2027-07-10", "Desktop"), (89, 34, "checkout", "2027-07-11", "Desktop"), (90, 10, "add", "2027-07-11", "Mobile"), (91, 11, "add", "2027-07-12", "Tablet"), (92, 12, "checkout", "2027-07-12", "Desktop"), (93, 13, "add", "2027-07-13", "Desktop"), (94, 14, "add", "2027-07-13", "Mobile"), (95, 15, "checkout", "2027-07-14", "Desktop"), (96, 16, "add", "2027-07-14", "Mobile"), (97, 17, "add", "2027-07-15", "Tablet"), (98, 18, "checkout", "2027-07-15", "Mobile"), (99, 19, "add", "2027-07-16", "Smart TV"), (100, 20, "add", "2027-07-16", "Mobile"), (101, 21, "checkout", "2027-07-17", "Tablet"), (102, 22, "add", "2027-07-17", "Desktop"), (103, 23, "add", "2027-07-18", "Desktop"), (104, 24, "checkout", "2027-07-18", "Desktop"), (105, 25, "add", "2027-07-19", "Mobile"), (106, 26, "add", "2027-07-19", "Smart TV"), (107, 27, "checkout", "2027-07-20", "Smart TV"), (108, 28, "add", "2027-07-20", "Tablet"), (109, 29, "add", "2027-07-21", "Smart TV"), (110, 30, "checkout", "2027-07-21", "Mobile"), (111, 31, "add", "2027-07-22", "Tablet"), (112, 32, "add", "2027-07-22", "Mobile"), (113, 33, "checkout", "2027-07-23", "Desktop"), (114, 34, "add", "2027-07-23", "Desktop"), (115, 10, "add", "2027-07-24", "Mobile"), (116, 11, "checkout", "2027-07-24", "Tablet"), (117, 12, "add", "2027-07-25", "Desktop"), (118, 13, "add", "2027-07-25", "Desktop"), (119, 14, "checkout", "2027-07-26", "Mobile"), (120, 15, "add", "2027-07-26", "Desktop"), (121, 16, "add", "2027-07-27", "Mobile"), (122, 17, "checkout", "2027-07-27", "Tablet"), (123, 18, "add", "2027-07-28", "Mobile"), (124, 19, "add", "2027-07-28", "Smart TV"), (125, 20, "checkout", "2027-07-29", "Mobile"), (126, 21, "add", "2027-07-29", "Tablet"), (127, 22, "add", "2027-07-30", "Desktop"), (128, 23, "checkout", "2027-07-30", "Desktop"), (129, 24, "add", "2027-07-31", "Desktop"), (130, 25, "add", "2027-08-01", "Mobile"), (131, 26, "checkout", "2027-08-01", "Smart TV"), (132, 27, "add", "2027-08-02", "Smart TV"), (133, 28, "add", "2027-08-02", "Tablet"), (134, 29, "checkout", "2027-08-03", "Smart TV"), (135, 30, "add", "2027-08-03", "Mobile"), (136, 31, "add", "2027-08-04", "Tablet"), (137, 32, "checkout", "2027-08-04", "Mobile"), (138, 33, "add", "2027-08-05", "Desktop"), (139, 34, "add", "2027-08-05", "Desktop"), (140, 10, "checkout", "2027-08-06", "Mobile"), (141, 11, "add", "2027-08-06", "Tablet"), (142, 12, "add", "2027-08-07", "Desktop"), (143, 13, "checkout", "2027-08-07", "Desktop"), (144, 14, "add", "2027-08-08", "Mobile"), (145, 15, "add", "2027-08-08", "Desktop"), (146, 16, "checkout", "2027-08-09", "Mobile"), (147, 17, "add", "2027-08-09", "Tablet"), (148, 18, "add", "2027-08-10", "Mobile"), (149, 19, "checkout", "2027-08-10", "Smart TV"), (150, 20, "add", "2027-08-11", "Mobile"), (151, 21, "add", "2027-08-11", "Tablet"), (152, 22, "checkout", "2027-08-12", "Desktop"), (153, 23, "add", "2027-08-12", "Desktop"), (154, 24, "add", "2027-08-13", "Desktop"), (155, 25, "checkout", "2027-08-13", "Mobile"), (156, 26, "add", "2027-08-14", "Smart TV"), (157, 27, "add", "2027-08-14", "Smart TV"), (158, 28, "checkout", "2027-08-15", "Tablet"), (159, 29, "add", "2027-08-15", "Smart TV"), (160, 30, "add", "2027-08-16", "Mobile"), (161, 31, "checkout", "2027-08-16", "Tablet"), (162, 32, "add", "2027-08-17", "Mobile"), (163, 33, "add", "2027-08-17", "Desktop"), (164, 34, "checkout", "2027-08-18", "Desktop"), (165, 10, "add", "2027-08-18", "Mobile"), (166, 11, "add", "2027-08-19", "Tablet"), (167, 12, "checkout", "2027-08-19", "Desktop"), (168, 13, "add", "2027-08-20", "Desktop"), (169, 14, "add", "2027-08-20", "Mobile"), (170, 15, "checkout", "2027-08-21", "Desktop"), (171, 16, "add", "2027-08-21", "Mobile"), (172, 17, "add", "2027-08-22", "Tablet"), (173, 18, "checkout", "2027-08-22", "Mobile"), (174, 19, "add", "2027-08-23", "Smart TV"), (175, 20, "add", "2027-08-23", "Mobile"), (176, 21, "checkout", "2027-08-24", "Tablet"), (177, 22, "add", "2027-08-24", "Desktop"), (178, 23, "add", "2027-08-25", "Desktop"), (179, 24, "checkout", "2027-08-25", "Desktop"), (180, 25, "add", "2027-08-26", "Mobile"), (181, 26, "add", "2027-08-26", "Smart TV"), (182, 27, "checkout", "2027-08-27", "Smart TV"), (183, 28, "add", "2027-08-27", "Tablet"), (184, 29, "add", "2027-08-28", "Smart TV"), (185, 30, "checkout", "2027-08-28", "Mobile"), (186, 31, "add", "2027-08-29", "Tablet"), (187, 32, "add", "2027-08-29", "Mobile"), (188, 33, "checkout", "2027-08-30", "Desktop"), (189, 34, "add", "2027-08-30", "Desktop"), (190, 10, "add", "2027-08-31", "Mobile"), (191, 11, "checkout", "2027-09-01", "Tablet"), (192, 12, "add", "2027-09-01", "Desktop"), (193, 13, "add", "2027-09-02", "Desktop"), (194, 14, "checkout", "2027-09-02", "Mobile"), (195, 15, "add", "2027-09-03", "Desktop"), (196, 16, "add", "2027-09-03", "Mobile"), (197, 17, "checkout", "2027-09-04", "Tablet"), (198, 18, "add", "2027-09-04", "Mobile"), (199, 19, "add", "2027-09-05", "Smart TV"), (200, 20, "checkout", "2027-09-05", "Mobile"), (201, 21, "add", "2027-09-06", "Tablet"), (202, 22, "add", "2027-09-06", "Desktop"), (203, 23, "checkout", "2027-09-07", "Desktop"), (204, 24, "add", "2027-09-07", "Desktop"), (205, 25, "add", "2027-09-08", "Mobile"), (206, 26, "checkout", "2027-09-08", "Smart TV"), (207, 27, "add", "2027-09-09", "Smart TV"), (208, 28, "add", "2027-09-09", "Tablet"), (209, 29, "checkout", "2027-09-10", "Smart TV"), (210, 30, "add", "2027-09-10", "Mobile"), (211, 31, "add", "2027-09-11", "Tablet"), (212, 32, "checkout", "2027-09-11", "Mobile"), (213, 33, "add", "2027-09-12", "Desktop"), (214, 34, "add", "2027-09-12", "Desktop"), (215, 10, "checkout", "2027-09-13", "Mobile"), (216, 11, "add", "2027-09-13", "Tablet"), (217, 12, "add", "2027-09-14", "Desktop"), (218, 13, "checkout", "2027-09-14", "Desktop"), (219, 14, "add", "2027-09-15", "Mobile"), (220, 15, "add", "2027-09-15", "Desktop"), (221, 16, "checkout", "2027-09-16", "Mobile"), (222, 17, "add", "2027-09-16", "Tablet"), (223, 18, "add", "2027-09-17", "Mobile"), (224, 19, "checkout", "2027-09-17", "Smart TV"), (225, 20, "add", "2027-09-18", "Mobile"), (226, 21, "add", "2027-09-18", "Tablet"), (227, 22, "checkout", "2027-09-19", "Desktop"), (228, 23, "add", "2027-09-19", "Desktop"), (229, 24, "add", "2027-09-20", "Desktop"), (230, 25, "checkout", "2027-09-20", "Mobile"), (231, 26, "add", "2027-09-21", "Smart TV"), (232, 27, "add", "2027-09-21", "Smart TV"), (233, 28, "checkout", "2027-09-22", "Tablet"), (234, 29, "add", "2027-09-22", "Smart TV"), (235, 30, "add", "2027-09-23", "Mobile"), (236, 31, "checkout", "2027-09-23", "Tablet"), (237, 32, "add", "2027-09-24", "Mobile"), (238, 33, "add", "2027-09-24", "Desktop"), (239, 34, "checkout", "2027-09-25", "Desktop"), (240, 10, "add", "2027-09-25", "Mobile"), (241, 11, "add", "2027-09-26", "Tablet"), (242, 12, "checkout", "2027-09-26", "Desktop"), (243, 13, "add", "2027-09-27", "Desktop"), (244, 14, "add", "2027-09-27", "Mobile"), (245, 15, "checkout", "2027-09-28", "Desktop"), (246, 16, "add", "2027-09-28", "Mobile"), (247, 17, "add", "2027-09-29", "Tablet"), (248, 18, "checkout", "2027-09-29", "Mobile"), (249, 19, "add", "2027-09-30", "Smart TV"), (250, 20, "add", "2027-09-30", "Mobile"), (251, 21, "checkout", "2027-10-01", "Tablet"), (252, 22, "add", "2027-10-01", "Desktop"), (32, 23, "add", "2027-10-02", "Desktop"), (33, 24, "checkout", "2027-10-02", "Desktop"), (34, 25, "add", "2027-10-03", "Mobile"), (35, 26, "add", "2027-10-03", "Smart TV"), (36, 27, "checkout", "2027-10-04", "Smart TV"), (37, 28, "add", "2027-10-04", "Tablet"), (38, 29, "add", "2027-10-05", "Smart TV"), (39, 30, "checkout", "2027-10-05", "Mobile"), (40, 31, "add", "2027-10-06", "Tablet"), (41, 32, "add", "2027-10-06", "Mobile"), (42, 33, "checkout", "2027-10-07", "Desktop"), (43, 34, "add", "2027-10-07", "Desktop"), (44, 10, "add", "2027-10-08", "Mobile"), (45, 11, "checkout", "2027-10-08", "Tablet"), (46, 12, "add", "2027-10-09", "Desktop"), (47, 13, "add", "2027-10-09", "Desktop"), (48, 14, "checkout", "2027-10-10", "Mobile"), (49, 15, "add", "2027-10-10", "Desktop"), (50, 16, "add", "2027-10-11", "Mobile"), (51, 17, "checkout", "2027-10-11", "Tablet"), (52, 18, "add", "2027-10-12", "Mobile"), (53, 19, "add", "2027-10-12", "Smart TV"), (54, 20, "checkout", "2027-10-13", "Mobile"), (55, 21, "add", "2027-10-13", "Tablet"), (56, 22, "add", "2027-10-14", "Desktop"), (57, 23, "checkout", "2027-10-14", "Desktop"), (58, 24, "add", "2027-10-15", "Desktop"), (59, 25, "add", "2027-10-15", "Mobile"), (60, 26, "checkout", "2027-10-16", "Smart TV"), (61, 27, "add", "2027-10-16", "Smart TV"), (62, 28, "add", "2027-10-17", "Tablet"), (63, 29, "checkout", "2027-10-17", "Smart TV"), (64, 30, "add", "2027-10-18", "Mobile"), (65, 31, "add", "2027-10-18", "Tablet"), (66, 32, "checkout", "2027-10-19", "Mobile"), (67, 33, "add", "2027-10-19", "Desktop"), (68, 34, "add", "2027-10-20", "Desktop"), (69, 10, "checkout", "2027-10-20", "Mobile"), (70, 11, "add", "2027-10-21", "Tablet"), (71, 12, "add", "2027-10-21", "Desktop"), (72, 13, "checkout", "2027-10-22", "Desktop"), (73, 14, "add", "2027-10-22", "Mobile"), (74, 15, "add", "2027-10-23", "Desktop"), (75, 16, "checkout", "2027-10-23", "Mobile"), (76, 17, "add", "2027-10-24", "Tablet"), (77, 18, "add", "2027-10-24", "Mobile"), (78, 19, "checkout", "2027-10-25", "Smart TV"), (79, 20, "add", "2027-10-25", "Mobile"), (80, 21, "add", "2027-10-26", "Tablet"), (81, 22, "checkout", "2027-10-26", "Desktop"), (82, 23, "add", "2027-10-27", "Desktop"), (83, 24, "add", "2027-10-27", "Desktop"), (84, 25, "checkout", "2027-10-28", "Mobile"), (85, 26, "add", "2027-10-28", "Smart TV"), (86, 27, "add", "2027-10-29", "Smart TV"), (87, 28, "checkout", "2027-10-29", "Tablet"), (88, 29, "add", "2027-10-30", "Smart TV"), (89, 30, "add", "2027-10-30", "Mobile"), (90, 31, "checkout", "2027-10-31", "Tablet"), (91, 32, "add", "2027-10-31", "Mobile"), (92, 33, "add", "2027-11-01", "Desktop"), (93, 34, "checkout", "2027-11-01", "Desktop"), (94, 10, "add", "2027-11-02", "Mobile"), (95, 11, "add", "2027-11-02", "Tablet"), (96, 12, "checkout", "2027-11-03", "Desktop"), (97, 13, "add", "2027-11-03", "Desktop"), (98, 14, "add", "2027-11-04", "Mobile"), (99, 15, "checkout", "2027-11-04", "Desktop"), (100, 16, "add", "2027-11-05", "Mobile"), (101, 17, "add", "2027-11-05", "Tablet"), (102, 18, "checkout", "2027-11-06", "Mobile"), (103, 19, "add", "2027-11-06", "Smart TV"), (104, 20, "add", "2027-11-07", "Mobile"), (105, 21, "checkout", "2027-11-07", "Tablet"), (106, 22, "add", "2027-11-08", "Desktop"), (107, 23, "add", "2027-11-08", "Desktop"), (108, 24, "checkout", "2027-11-09", "Desktop"), (109, 25, "add", "2027-11-09", "Mobile"), (110, 26, "add", "2027-11-10", "Smart TV"), (111, 27, "checkout", "2027-11-10", "Smart TV"), (112, 28, "add", "2027-11-11", "Tablet"), (113, 29, "add", "2027-11-11", "Smart TV"), (114, 30, "checkout", "2027-11-12", "Mobile"), (115, 31, "add", "2027-11-12", "Tablet"), (116, 32, "add", "2027-11-13", "Mobile"), (117, 33, "checkout", "2027-11-13", "Desktop"), (118, 34, "add", "2027-11-14", "Desktop"), (119, 10, "add", "2027-11-14", "Mobile"), (120, 11, "checkout", "2027-11-15", "Tablet"), (121, 12, "add", "2027-11-15", "Desktop"), (122, 13, "add", "2027-11-16", "Desktop"), (123, 14, "checkout", "2027-11-16", "Mobile"), (124, 15, "add", "2027-11-17", "Desktop"), (125, 16, "add", "2027-11-17", "Mobile"), (126, 17, "checkout", "2027-11-18", "Tablet"), (127, 18, "add", "2027-11-18", "Mobile"), (128, 19, "add", "2027-11-19", "Smart TV"), (129, 20, "checkout", "2027-11-19", "Mobile"), (130, 21, "add", "2027-11-20", "Tablet"), (131, 22, "add", "2027-11-20", "Desktop"), (132, 23, "checkout", "2027-11-21", "Desktop"), (133, 24, "add", "2027-11-21", "Desktop"), (134, 25, "add", "2027-11-22", "Mobile"), (135, 26, "checkout", "2027-11-22", "Smart TV"), (136, 27, "add", "2027-11-23", "Smart TV"), (137, 28, "add", "2027-11-23", "Tablet"), (138, 29, "checkout", "2027-11-24", "Smart TV"), (139, 30, "add", "2027-11-24", "Mobile"), (140, 31, "add", "2027-11-25", "Tablet"), (141, 32, "checkout", "2027-11-25", "Mobile"), (142, 33, "add", "2027-11-26", "Desktop"), (143, 34, "add", "2027-11-26", "Desktop"), (144, 10, "checkout", "2027-11-27", "Mobile"), (145, 11, "add", "2027-11-27", "Tablet"), (146, 12, "add", "2027-11-28", "Desktop"), (147, 13, "checkout", "2027-11-28", "Desktop"), (148, 14, "add", "2027-11-29", "Mobile"), (149, 15, "add", "2027-11-29", "Desktop"), (150, 16, "checkout", "2027-11-30", "Mobile"), (151, 17, "add", "2027-11-30", "Tablet"), (152, 18, "checkout", "2027-12-01", "Mobile")')

    # cur.execute('INSERT INTO cart_actions (user_id, product_id, action, action_date, device_category) VALUES (32, 10, "add", "2026-01-01", "Mobile"), (33, 11, "checkout", "2026-01-01", "Desktop"), (34, 12, "add", "2026-01-02", "Tablet"), (35, 13, "add", "2026-01-02", "Desktop"), (36, 14, "checkout", "2026-01-03", "Mobile"), (37, 15, "add", "2026-01-03", "Desktop"), (38, 16, "add", "2026-01-04", "Mobile"), (39, 17, "checkout", "2026-01-04", "Tablet"), (40, 18, "add", "2026-01-05", "Mobile"), (41, 19, "add", "2026-01-05", "Smart TV"), (42, 20, "checkout", "2026-01-06", "Mobile"), (43, 21, "add", "2026-01-06", "Tablet"), (44, 22, "add", "2026-01-07", "Desktop"), (45, 23, "checkout", "2026-01-07", "Desktop"), (46, 24, "add", "2026-01-08", "Desktop"), (47, 25, "add", "2026-01-08", "Mobile"), (48, 26, "checkout", "2026-01-09", "Smart TV"), (49, 27, "add", "2026-01-09", "Smart TV"), (50, 28, "add", "2026-01-10", "Tablet"), (51, 29, "checkout", "2026-01-10", "Smart TV"), (52, 30, "add", "2026-01-11", "Mobile"), (53, 31, "add", "2026-01-11", "Tablet"), (54, 32, "checkout", "2026-01-12", "Mobile"), (55, 33, "add", "2026-01-12", "Desktop"), (56, 34, "add", "2026-01-13", "Desktop"), (57, 10, "checkout", "2026-01-13", "Mobile"), (58, 11, "add", "2026-01-14", "Tablet"), (59, 12, "add", "2026-01-14", "Desktop"), (60, 13, "checkout", "2026-01-15", "Desktop"), (61, 14, "add", "2026-01-15", "Mobile"), (62, 15, "add", "2026-01-16", "Desktop"), (63, 16, "checkout", "2026-01-16", "Mobile"), (64, 17, "add", "2026-01-17", "Tablet"), (65, 18, "add", "2026-01-17", "Mobile"), (66, 19, "checkout", "2026-01-18", "Smart TV"), (67, 20, "add", "2026-01-18", "Mobile"), (68, 21, "add", "2026-01-19", "Tablet"), (69, 22, "checkout", "2026-01-19", "Desktop"), (70, 23, "add", "2026-01-20", "Desktop"), (71, 24, "add", "2026-01-20", "Desktop"), (72, 25, "checkout", "2026-01-21", "Mobile"), (73, 26, "add", "2026-01-21", "Smart TV"), (74, 27, "add", "2026-01-22", "Smart TV"), (75, 28, "checkout", "2026-01-22", "Tablet"), (76, 29, "add", "2026-01-23", "Smart TV"), (77, 30, "add", "2026-01-23", "Mobile"), (78, 31, "checkout", "2026-01-24", "Tablet"), (79, 32, "add", "2026-01-24", "Mobile"), (80, 33, "add", "2026-01-25", "Desktop"), (81, 34, "checkout", "2026-01-25", "Desktop"), (82, 10, "add", "2026-01-26", "Mobile"), (83, 11, "add", "2026-01-26", "Tablet"), (84, 12, "checkout", "2026-01-27", "Desktop"), (85, 13, "add", "2026-01-27", "Desktop"), (86, 14, "add", "2026-01-28", "Mobile"), (87, 15, "checkout", "2026-01-28", "Desktop"), (88, 16, "add", "2026-01-29", "Mobile"), (89, 17, "add", "2026-01-29", "Tablet"), (90, 18, "checkout", "2026-01-30", "Mobile"), (91, 19, "add", "2026-01-30", "Smart TV"), (92, 20, "add", "2026-01-31", "Mobile"), (93, 21, "checkout", "2026-02-01", "Tablet"), (94, 22, "add", "2026-02-01", "Desktop"), (95, 23, "add", "2026-02-02", "Desktop"), (96, 24, "checkout", "2026-02-02", "Desktop"), (97, 25, "add", "2026-02-03", "Mobile"), (98, 26, "add", "2026-02-03", "Smart TV"), (99, 27, "checkout", "2026-02-04", "Smart TV"), (100, 28, "add", "2026-02-04", "Tablet"), (101, 29, "add", "2026-02-05", "Smart TV"), (102, 30, "checkout", "2026-02-05", "Mobile"), (103, 31, "add", "2026-02-06", "Tablet"), (104, 32, "add", "2026-02-06", "Mobile"), (105, 33, "checkout", "2026-02-07", "Desktop"), (106, 34, "add", "2026-02-07", "Desktop"), (107, 10, "add", "2026-02-08", "Mobile"), (108, 11, "checkout", "2026-02-08", "Tablet"), (109, 12, "add", "2026-02-09", "Desktop"), (110, 13, "add", "2026-02-09", "Desktop"), (111, 14, "checkout", "2026-02-10", "Mobile"), (112, 15, "add", "2026-02-10", "Desktop"), (113, 16, "add", "2026-02-11", "Mobile"), (114, 17, "checkout", "2026-02-11", "Tablet"), (115, 18, "add", "2026-02-12", "Mobile"), (116, 19, "add", "2026-02-12", "Smart TV"), (117, 20, "checkout", "2026-02-13", "Mobile"), (118, 21, "add", "2026-02-13", "Tablet"), (119, 22, "add", "2026-02-14", "Desktop"), (120, 23, "checkout", "2026-02-14", "Desktop"), (121, 24, "add", "2026-02-15", "Desktop"), (122, 25, "add", "2026-02-15", "Mobile"), (123, 26, "checkout", "2026-02-16", "Smart TV"), (124, 27, "add", "2026-02-16", "Smart TV"), (125, 28, "add", "2026-02-17", "Tablet"), (126, 29, "checkout", "2026-02-17", "Smart TV"), (127, 30, "add", "2026-02-18", "Mobile"), (128, 31, "add", "2026-02-18", "Tablet"), (129, 32, "checkout", "2026-02-19", "Mobile"), (130, 33, "add", "2026-02-19", "Desktop"), (131, 34, "add", "2026-02-20", "Desktop"), (132, 10, "checkout", "2026-02-20", "Mobile"), (133, 11, "add", "2026-02-21", "Tablet"), (134, 12, "add", "2026-02-21", "Desktop"), (135, 13, "checkout", "2026-02-22", "Desktop"), (136, 14, "add", "2026-02-22", "Mobile"), (137, 15, "add", "2026-02-23", "Desktop"), (138, 16, "checkout", "2026-02-23", "Mobile"), (139, 17, "add", "2026-02-24", "Tablet"), (140, 18, "add", "2026-02-24", "Mobile"), (141, 19, "checkout", "2026-02-25", "Smart TV"), (142, 20, "add", "2026-02-25", "Mobile"), (143, 21, "add", "2026-02-26", "Tablet"), (144, 22, "checkout", "2026-02-26", "Desktop"), (145, 23, "add", "2026-02-27", "Desktop"), (146, 24, "add", "2026-02-27", "Desktop"), (147, 25, "checkout", "2026-02-28", "Mobile"), (148, 26, "add", "2026-02-28", "Smart TV"), (149, 27, "add", "2026-03-01", "Smart TV"), (150, 28, "checkout", "2026-03-01", "Tablet"), (151, 29, "add", "2026-03-02", "Smart TV"), (152, 30, "add", "2026-03-02", "Mobile"), (153, 31, "checkout", "2026-03-03", "Tablet"), (154, 32, "add", "2026-03-03", "Mobile"), (155, 33, "add", "2026-03-04", "Desktop"), (156, 34, "checkout", "2026-03-04", "Desktop"), (157, 10, "add", "2026-03-05", "Mobile"), (158, 11, "add", "2026-03-05", "Tablet"), (159, 12, "checkout", "2026-03-06", "Desktop"), (160, 13, "add", "2026-03-06", "Desktop"), (161, 14, "add", "2026-03-07", "Mobile"), (162, 15, "checkout", "2026-03-07", "Desktop"), (163, 16, "add", "2026-03-08", "Mobile"), (164, 17, "add", "2026-03-08", "Tablet"), (165, 18, "checkout", "2026-03-09", "Mobile"), (166, 19, "add", "2026-03-09", "Smart TV"), (167, 20, "add", "2026-03-10", "Mobile"), (168, 21, "checkout", "2026-03-10", "Tablet"), (169, 22, "add", "2026-03-11", "Desktop"), (170, 23, "add", "2026-03-11", "Desktop"), (171, 24, "checkout", "2026-03-12", "Desktop"), (172, 25, "add", "2026-03-12", "Mobile"), (173, 26, "add", "2026-03-13", "Smart TV"), (174, 27, "checkout", "2026-03-13", "Smart TV"), (175, 28, "add", "2026-03-14", "Tablet"), (176, 29, "add", "2026-03-14", "Smart TV"), (177, 30, "checkout", "2026-03-15", "Mobile"), (178, 31, "add", "2026-03-15", "Tablet"), (179, 32, "add", "2026-03-16", "Mobile"), (180, 33, "checkout", "2026-03-16", "Desktop"), (181, 34, "add", "2026-03-17", "Desktop"), (182, 10, "add", "2026-03-17", "Mobile"), (183, 11, "checkout", "2026-03-18", "Tablet"), (184, 12, "add", "2026-03-18", "Desktop"), (185, 13, "add", "2026-03-19", "Desktop"), (186, 14, "checkout", "2026-03-19", "Mobile"), (187, 15, "add", "2026-03-20", "Desktop"), (188, 16, "add", "2026-03-20", "Mobile"), (189, 17, "checkout", "2026-03-21", "Tablet"), (190, 18, "add", "2026-03-21", "Mobile"), (191, 19, "add", "2026-03-22", "Smart TV"), (192, 20, "checkout", "2026-03-22", "Mobile"), (193, 21, "add", "2026-03-23", "Tablet"), (194, 22, "add", "2026-03-23", "Desktop"), (195, 23, "checkout", "2026-03-24", "Desktop"), (196, 24, "add", "2026-03-24", "Desktop"), (197, 25, "add", "2026-03-25", "Mobile"), (198, 26, "checkout", "2026-03-25", "Smart TV"), (199, 27, "add", "2026-03-26", "Smart TV"), (200, 28, "add", "2026-03-26", "Tablet"), (201, 29, "checkout", "2026-03-27", "Smart TV"), (202, 30, "add", "2026-03-27", "Mobile"), (203, 31, "add", "2026-03-28", "Tablet"), (204, 32, "checkout", "2026-03-28", "Mobile"), (205, 33, "add", "2026-03-29", "Desktop"), (206, 34, "add", "2026-03-29", "Desktop"), (207, 10, "checkout", "2026-03-30", "Mobile"), (208, 11, "add", "2026-03-30", "Tablet"), (209, 12, "add", "2026-03-31", "Desktop"), (210, 13, "checkout", "2026-04-01", "Desktop"), (211, 14, "add", "2026-04-01", "Mobile"), (212, 15, "add", "2026-04-02", "Desktop"), (213, 16, "checkout", "2026-04-02", "Mobile"), (214, 17, "add", "2026-04-03", "Tablet"), (215, 18, "add", "2026-04-03", "Mobile"), (216, 19, "checkout", "2026-04-04", "Smart TV"), (217, 20, "add", "2026-04-04", "Mobile"), (218, 21, "add", "2026-04-05", "Tablet"), (219, 22, "checkout", "2026-04-05", "Desktop"), (220, 23, "add", "2026-04-06", "Desktop"), (221, 24, "add", "2026-04-06", "Desktop"), (222, 25, "checkout", "2026-04-07", "Mobile"), (223, 26, "add", "2026-04-07", "Smart TV"), (224, 27, "add", "2026-04-08", "Smart TV"), (225, 28, "checkout", "2026-04-08", "Tablet"), (226, 29, "add", "2026-04-09", "Smart TV"), (227, 30, "add", "2026-04-09", "Mobile"), (228, 31, "checkout", "2026-04-10", "Tablet"), (229, 32, "add", "2026-04-10", "Mobile"), (230, 33, "add", "2026-04-11", "Desktop"), (231, 34, "checkout", "2026-04-11", "Desktop"), (232, 10, "add", "2026-04-12", "Mobile"), (233, 11, "add", "2026-04-12", "Tablet"), (234, 12, "checkout", "2026-04-13", "Desktop"), (235, 13, "add", "2026-04-13", "Desktop"), (236, 14, "add", "2026-04-14", "Mobile"), (237, 15, "checkout", "2026-04-14", "Desktop"), (238, 16, "add", "2026-04-15", "Mobile"), (239, 17, "add", "2026-04-15", "Tablet"), (240, 18, "checkout", "2026-04-16", "Mobile"), (241, 19, "add", "2026-04-16", "Smart TV"), (242, 20, "add", "2026-04-17", "Mobile"), (243, 21, "checkout", "2026-04-17", "Tablet"), (244, 22, "add", "2026-04-18", "Desktop"), (245, 23, "add", "2026-04-18", "Desktop"), (246, 24, "checkout", "2026-04-19", "Desktop"), (247, 25, "add", "2026-04-19", "Mobile"), (248, 26, "add", "2026-04-20", "Smart TV"), (249, 27, "checkout", "2026-04-20", "Smart TV"), (250, 28, "add", "2026-04-21", "Tablet"), (251, 29, "add", "2026-04-21", "Smart TV"), (252, 30, "checkout", "2026-04-22", "Mobile"), (32, 31, "add", "2026-04-22", "Tablet"), (33, 32, "add", "2026-04-23", "Mobile"), (34, 33, "checkout", "2026-04-23", "Desktop"), (35, 34, "add", "2026-04-24", "Desktop"), (36, 10, "add", "2026-04-24", "Mobile"), (37, 11, "checkout", "2026-04-25", "Tablet"), (38, 12, "add", "2026-04-25", "Desktop"), (39, 13, "add", "2026-04-26", "Desktop"), (40, 14, "checkout", "2026-04-26", "Mobile"), (41, 15, "add", "2026-04-27", "Desktop"), (42, 16, "add", "2026-04-27", "Mobile"), (43, 17, "checkout", "2026-04-28", "Tablet"), (44, 18, "add", "2026-04-28", "Mobile"), (45, 19, "add", "2026-04-29", "Smart TV"), (46, 20, "checkout", "2026-04-29", "Mobile"), (47, 21, "add", "2026-04-30", "Tablet"), (48, 22, "add", "2026-05-01", "Desktop"), (49, 23, "checkout", "2026-05-01", "Desktop"), (50, 24, "add", "2026-05-02", "Desktop"), (51, 25, "add", "2026-05-02", "Mobile"), (52, 26, "checkout", "2026-05-03", "Smart TV"), (53, 27, "add", "2026-05-03", "Smart TV"), (54, 28, "add", "2026-05-04", "Tablet"), (55, 29, "checkout", "2026-05-04", "Smart TV"), (56, 30, "add", "2026-05-05", "Mobile"), (57, 31, "add", "2026-05-05", "Tablet"), (58, 32, "checkout", "2026-05-06", "Mobile"), (59, 33, "add", "2026-05-06", "Desktop"), (60, 34, "add", "2026-05-07", "Desktop"), (61, 10, "checkout", "2026-05-07", "Mobile"), (62, 11, "add", "2026-05-08", "Tablet"), (63, 12, "add", "2026-05-08", "Desktop"), (64, 13, "checkout", "2026-05-09", "Desktop"), (65, 14, "add", "2026-05-09", "Mobile"), (66, 15, "add", "2026-05-10", "Desktop"), (67, 16, "checkout", "2026-05-10", "Mobile"), (68, 17, "add", "2026-05-11", "Tablet"), (69, 18, "add", "2026-05-11", "Mobile"), (70, 19, "checkout", "2026-05-12", "Smart TV"), (71, 20, "add", "2026-05-12", "Mobile"), (72, 21, "add", "2026-05-13", "Tablet"), (73, 22, "checkout", "2026-05-13", "Desktop"), (74, 23, "add", "2026-05-14", "Desktop"), (75, 24, "add", "2026-05-14", "Desktop"), (76, 25, "checkout", "2026-05-15", "Mobile"), (77, 26, "add", "2026-05-15", "Smart TV"), (78, 27, "add", "2026-05-16", "Smart TV"), (79, 28, "checkout", "2026-05-16", "Tablet"), (80, 29, "add", "2026-05-17", "Smart TV"), (81, 30, "add", "2026-05-17", "Mobile"), (82, 31, "checkout", "2026-05-18", "Tablet"), (83, 32, "add", "2026-05-18", "Mobile"), (84, 33, "add", "2026-05-19", "Desktop"), (85, 34, "checkout", "2026-05-19", "Desktop"), (86, 10, "add", "2026-05-20", "Mobile"), (87, 11, "add", "2026-05-20", "Tablet"), (88, 12, "checkout", "2026-05-21", "Desktop"), (89, 13, "add", "2026-05-21", "Desktop"), (90, 14, "add", "2026-05-22", "Mobile"), (91, 15, "checkout", "2026-05-22", "Desktop"), (92, 16, "add", "2026-05-23", "Mobile"), (93, 17, "add", "2026-05-23", "Tablet"), (94, 18, "checkout", "2026-05-24", "Mobile"), (95, 19, "add", "2026-05-24", "Smart TV"), (96, 20, "add", "2026-05-25", "Mobile"), (97, 21, "checkout", "2026-05-25", "Tablet"), (98, 22, "add", "2026-05-26", "Desktop"), (99, 23, "add", "2026-05-26", "Desktop"), (100, 24, "checkout", "2026-05-27", "Desktop"), (101, 25, "add", "2026-05-27", "Mobile"), (102, 26, "add", "2026-05-28", "Smart TV"), (103, 27, "checkout", "2026-05-28", "Smart TV"), (104, 28, "add", "2026-05-29", "Tablet"), (105, 29, "add", "2026-05-29", "Smart TV"), (106, 30, "checkout", "2026-05-30", "Mobile"), (107, 31, "add", "2026-05-30", "Tablet"), (108, 32, "add", "2026-05-31", "Mobile"), (109, 33, "checkout", "2026-06-01", "Desktop"), (110, 34, "add", "2026-06-01", "Desktop"), (111, 10, "add", "2026-06-02", "Mobile"), (112, 11, "checkout", "2026-06-02", "Tablet"), (113, 12, "add", "2026-06-03", "Desktop"), (114, 13, "add", "2026-06-03", "Desktop"), (115, 14, "checkout", "2026-06-04", "Mobile"), (116, 15, "add", "2026-06-04", "Desktop"), (117, 16, "add", "2026-06-05", "Mobile"), (118, 17, "checkout", "2026-06-05", "Tablet"), (119, 18, "add", "2026-06-06", "Mobile"), (120, 19, "add", "2026-06-06", "Smart TV"), (121, 20, "checkout", "2026-06-07", "Mobile"), (122, 21, "add", "2026-06-07", "Tablet"), (123, 22, "add", "2026-06-08", "Desktop"), (124, 23, "checkout", "2026-06-08", "Desktop"), (125, 24, "add", "2026-06-09", "Desktop"), (126, 25, "add", "2026-06-09", "Mobile"), (127, 26, "checkout", "2026-06-10", "Smart TV"), (128, 27, "add", "2026-06-10", "Smart TV"), (129, 28, "add", "2026-06-11", "Tablet"), (130, 29, "checkout", "2026-06-11", "Smart TV"), (131, 30, "add", "2026-06-12", "Mobile"), (132, 31, "add", "2026-06-12", "Tablet"), (133, 32, "checkout", "2026-06-13", "Mobile"), (134, 33, "add", "2026-06-13", "Desktop"), (135, 34, "add", "2026-06-14", "Desktop"), (136, 10, "checkout", "2026-06-14", "Mobile"), (137, 11, "add", "2026-06-15", "Tablet"), (138, 12, "add", "2026-06-15", "Desktop"), (139, 13, "checkout", "2026-06-16", "Desktop"), (140, 14, "add", "2026-06-16", "Mobile"), (141, 15, "add", "2026-06-17", "Desktop"), (142, 16, "checkout", "2026-06-17", "Mobile"), (143, 17, "add", "2026-06-18", "Tablet"), (144, 18, "add", "2026-06-18", "Mobile"), (145, 19, "checkout", "2026-06-19", "Smart TV"), (146, 20, "add", "2026-06-19", "Mobile"), (147, 21, "add", "2026-06-20", "Tablet"), (148, 22, "checkout", "2026-06-20", "Desktop"), (149, 23, "add", "2026-06-21", "Desktop"), (150, 24, "add", "2026-06-21", "Desktop"), (151, 25, "checkout", "2026-06-22", "Mobile"), (152, 26, "add", "2026-06-22", "Smart TV"), (153, 27, "add", "2026-06-23", "Smart TV"), (154, 28, "checkout", "2026-06-23", "Tablet"), (155, 29, "add", "2026-06-24", "Smart TV"), (156, 30, "add", "2026-06-24", "Mobile"), (157, 31, "checkout", "2026-06-25", "Tablet"), (158, 32, "add", "2026-06-25", "Mobile"), (159, 33, "add", "2026-06-26", "Desktop"), (160, 34, "checkout", "2026-06-26", "Desktop"), (161, 10, "add", "2026-06-27", "Mobile"), (162, 11, "add", "2026-06-27", "Tablet"), (163, 12, "checkout", "2026-06-28", "Desktop"), (164, 13, "add", "2026-06-28", "Desktop"), (165, 14, "add", "2026-06-29", "Mobile"), (166, 15, "checkout", "2026-06-29", "Desktop"), (167, 16, "add", "2026-06-30", "Mobile"), (168, 17, "add", "2026-07-01", "Tablet"), (169, 18, "checkout", "2026-07-01", "Mobile"), (170, 19, "add", "2026-07-02", "Smart TV"), (171, 20, "add", "2026-07-02", "Mobile"), (172, 21, "checkout", "2026-07-03", "Tablet"), (173, 22, "add", "2026-07-03", "Desktop"), (174, 23, "add", "2026-07-04", "Desktop"), (175, 24, "checkout", "2026-07-04", "Desktop"), (176, 25, "add", "2026-07-05", "Mobile"), (177, 26, "add", "2026-07-05", "Smart TV"), (178, 27, "checkout", "2026-07-06", "Smart TV"), (179, 28, "add", "2026-07-06", "Tablet"), (180, 29, "add", "2026-07-07", "Smart TV"), (181, 30, "checkout", "2026-07-07", "Mobile"), (182, 31, "add", "2026-07-08", "Tablet"), (183, 32, "add", "2026-07-08", "Mobile"), (184, 33, "checkout", "2026-07-09", "Desktop"), (185, 34, "add", "2026-07-09", "Desktop"), (186, 10, "add", "2026-07-10", "Mobile"), (187, 11, "checkout", "2026-07-10", "Tablet"), (188, 12, "add", "2026-07-11", "Desktop"), (189, 13, "add", "2026-07-11", "Desktop"), (190, 14, "checkout", "2026-07-12", "Mobile"), (191, 15, "add", "2026-07-12", "Desktop"), (192, 16, "add", "2026-07-13", "Mobile"), (193, 17, "checkout", "2026-07-13", "Tablet"), (194, 18, "add", "2026-07-14", "Mobile"), (195, 19, "add", "2026-07-14", "Smart TV"), (196, 20, "checkout", "2026-07-15", "Mobile"), (197, 21, "add", "2026-07-15", "Tablet"), (198, 22, "add", "2026-07-16", "Desktop"), (199, 23, "checkout", "2026-07-16", "Desktop"), (200, 24, "add", "2026-07-17", "Desktop"), (201, 25, "add", "2026-07-17", "Mobile"), (202, 26, "checkout", "2026-07-18", "Smart TV"), (203, 27, "add", "2026-07-18", "Smart TV"), (204, 28, "add", "2026-07-19", "Tablet"), (205, 29, "checkout", "2026-07-19", "Smart TV"), (206, 30, "add", "2026-07-20", "Mobile"), (207, 31, "add", "2026-07-20", "Tablet"), (208, 32, "checkout", "2026-07-21", "Mobile"), (209, 33, "add", "2026-07-21", "Desktop"), (210, 34, "add", "2026-07-22", "Desktop"), (211, 10, "checkout", "2026-07-22", "Mobile"), (212, 11, "add", "2026-07-23", "Tablet"), (213, 12, "add", "2026-07-23", "Desktop"), (214, 13, "checkout", "2026-07-24", "Desktop"), (215, 14, "add", "2026-07-24", "Mobile"), (216, 15, "add", "2026-07-25", "Desktop"), (217, 16, "checkout", "2026-07-25", "Mobile"), (218, 17, "add", "2026-07-26", "Tablet"), (219, 18, "add", "2026-07-26", "Mobile"), (220, 19, "checkout", "2026-07-27", "Smart TV"), (221, 20, "add", "2026-07-27", "Mobile"), (222, 21, "add", "2026-07-28", "Tablet"), (223, 22, "checkout", "2026-07-28", "Desktop"), (224, 23, "add", "2026-07-29", "Desktop"), (225, 24, "add", "2026-07-29", "Desktop"), (226, 25, "checkout", "2026-07-30", "Mobile"), (227, 26, "add", "2026-07-30", "Smart TV"), (228, 27, "add", "2026-07-31", "Smart TV"), (229, 28, "checkout", "2026-08-01", "Tablet"), (230, 29, "add", "2026-08-01", "Smart TV"), (231, 30, "add", "2026-08-02", "Mobile"), (232, 31, "checkout", "2026-08-02", "Tablet"), (233, 32, "add", "2026-08-03", "Mobile"), (234, 33, "add", "2026-08-03", "Desktop"), (235, 34, "checkout", "2026-08-04", "Desktop"), (236, 10, "add", "2026-08-04", "Mobile"), (237, 11, "add", "2026-08-05", "Tablet"), (238, 12, "checkout", "2026-08-05", "Desktop"), (239, 13, "add", "2026-08-06", "Desktop"), (240, 14, "add", "2026-08-06", "Mobile"), (241, 15, "checkout", "2026-08-07", "Desktop"), (242, 16, "add", "2026-08-07", "Mobile"), (243, 17, "add", "2026-08-08", "Tablet"), (244, 18, "checkout", "2026-08-08", "Mobile"), (245, 19, "add", "2026-08-09", "Smart TV"), (246, 20, "add", "2026-08-09", "Mobile"), (247, 21, "checkout", "2026-08-10", "Tablet"), (248, 22, "add", "2026-08-10", "Desktop"), (249, 23, "add", "2026-08-11", "Desktop"), (250, 24, "checkout", "2026-08-11", "Desktop"), (251, 25, "add", "2026-08-12", "Mobile"), (252, 26, "add", "2026-08-12", "Smart TV"), (32, 27, "checkout", "2026-08-13", "Smart TV"), (33, 28, "add", "2026-08-13", "Tablet"), (34, 29, "add", "2026-08-14", "Smart TV"), (35, 30, "checkout", "2026-08-14", "Mobile"), (36, 31, "add", "2026-08-15", "Tablet"), (37, 32, "add", "2026-08-15", "Mobile"), (38, 33, "checkout", "2026-08-16", "Desktop"), (39, 34, "add", "2026-08-16", "Desktop"), (40, 10, "add", "2026-08-17", "Mobile"), (41, 11, "checkout", "2026-08-17", "Tablet"), (42, 12, "add", "2026-08-18", "Desktop"), (43, 13, "add", "2026-08-18", "Desktop"), (44, 14, "checkout", "2026-08-19", "Mobile"), (45, 15, "add", "2026-08-19", "Desktop"), (46, 16, "add", "2026-08-20", "Mobile"), (47, 17, "checkout", "2026-08-20", "Tablet"), (48, 18, "add", "2026-08-21", "Mobile"), (49, 19, "add", "2026-08-21", "Smart TV"), (50, 20, "checkout", "2026-08-22", "Mobile"), (51, 21, "add", "2026-08-22", "Tablet"), (52, 22, "add", "2026-08-23", "Desktop"), (53, 23, "checkout", "2026-08-23", "Desktop"), (54, 24, "add", "2026-08-24", "Desktop"), (55, 25, "add", "2026-08-24", "Mobile"), (56, 26, "checkout", "2026-08-25", "Smart TV"), (57, 27, "add", "2026-08-25", "Smart TV"), (58, 28, "add", "2026-08-26", "Tablet"), (59, 29, "checkout", "2026-08-26", "Smart TV"), (60, 30, "add", "2026-08-27", "Mobile"), (61, 31, "add", "2026-08-27", "Tablet"), (62, 32, "checkout", "2026-08-28", "Mobile"), (63, 33, "add", "2026-08-28", "Desktop"), (64, 34, "add", "2026-08-29", "Desktop"), (65, 10, "checkout", "2026-08-29", "Mobile"), (66, 11, "add", "2026-08-30", "Tablet"), (67, 12, "add", "2026-08-30", "Desktop"), (68, 13, "checkout", "2026-08-31", "Desktop"), (69, 14, "add", "2026-09-01", "Mobile"), (70, 15, "add", "2026-09-01", "Desktop"), (71, 16, "checkout", "2026-09-02", "Mobile"), (72, 17, "add", "2026-09-02", "Tablet"), (73, 18, "add", "2026-09-03", "Mobile"), (74, 19, "checkout", "2026-09-03", "Smart TV"), (75, 20, "add", "2026-09-04", "Mobile"), (76, 21, "add", "2026-09-04", "Tablet"), (77, 22, "checkout", "2026-09-05", "Desktop"), (78, 23, "add", "2026-09-05", "Desktop"), (79, 24, "add", "2026-09-06", "Desktop"), (80, 25, "checkout", "2026-09-06", "Mobile"), (81, 26, "add", "2026-09-07", "Smart TV"), (82, 27, "add", "2026-09-07", "Smart TV"), (83, 28, "checkout", "2026-09-08", "Tablet"), (84, 29, "add", "2026-09-08", "Smart TV"), (85, 30, "add", "2026-09-09", "Mobile"), (86, 31, "checkout", "2026-09-09", "Tablet"), (87, 32, "add", "2026-09-10", "Mobile"), (88, 33, "add", "2026-09-10", "Desktop"), (89, 34, "checkout", "2026-09-11", "Desktop"), (90, 10, "add", "2026-09-11", "Mobile"), (91, 11, "add", "2026-09-12", "Tablet"), (92, 12, "checkout", "2026-09-12", "Desktop"), (93, 13, "add", "2026-09-13", "Desktop"), (94, 14, "add", "2026-09-13", "Mobile"), (95, 15, "checkout", "2026-09-14", "Desktop"), (96, 16, "add", "2026-09-14", "Mobile"), (97, 17, "add", "2026-09-15", "Tablet"), (98, 18, "checkout", "2026-09-15", "Mobile"), (99, 19, "add", "2026-09-16", "Smart TV"), (100, 20, "add", "2026-09-16", "Mobile"), (101, 21, "checkout", "2026-09-17", "Tablet"), (102, 22, "add", "2026-09-17", "Desktop"), (103, 23, "add", "2026-09-18", "Desktop"), (104, 24, "checkout", "2026-09-18", "Desktop"), (105, 25, "add", "2026-09-19", "Mobile"), (106, 26, "add", "2026-09-19", "Smart TV"), (107, 27, "checkout", "2026-09-20", "Smart TV"), (108, 28, "add", "2026-09-20", "Tablet"), (109, 29, "add", "2026-09-21", "Smart TV"), (110, 30, "checkout", "2026-09-21", "Mobile"), (111, 31, "add", "2026-09-22", "Tablet"), (112, 32, "add", "2026-09-22", "Mobile"), (113, 33, "checkout", "2026-09-23", "Desktop"), (114, 34, "add", "2026-09-23", "Desktop"), (115, 10, "add", "2026-09-24", "Mobile"), (116, 11, "checkout", "2026-09-24", "Tablet"), (117, 12, "add", "2026-09-25", "Desktop"), (118, 13, "add", "2026-09-25", "Desktop"), (119, 14, "checkout", "2026-09-26", "Mobile"), (120, 15, "add", "2026-09-26", "Desktop"), (121, 16, "add", "2026-09-27", "Mobile"), (122, 17, "checkout", "2026-09-27", "Tablet"), (123, 18, "add", "2026-09-28", "Mobile"), (124, 19, "add", "2026-09-28", "Smart TV"), (125, 20, "checkout", "2026-09-29", "Mobile"), (126, 21, "add", "2026-09-29", "Tablet"), (127, 22, "add", "2026-09-30", "Desktop"), (128, 23, "checkout", "2026-10-01", "Desktop"), (129, 24, "add", "2026-10-01", "Desktop"), (130, 25, "add", "2026-10-02", "Mobile"), (131, 26, "checkout", "2026-10-02", "Smart TV"), (132, 27, "add", "2026-10-03", "Smart TV"), (133, 28, "add", "2026-10-03", "Tablet"), (134, 29, "checkout", "2026-10-04", "Smart TV"), (135, 30, "add", "2026-10-04", "Mobile"), (136, 31, "add", "2026-10-05", "Tablet"), (137, 32, "checkout", "2026-10-05", "Mobile"), (138, 33, "add", "2026-10-06", "Desktop"), (139, 34, "add", "2026-10-06", "Desktop"), (140, 10, "checkout", "2026-10-07", "Mobile"), (141, 11, "add", "2026-10-07", "Tablet"), (142, 12, "add", "2026-10-08", "Desktop"), (143, 13, "checkout", "2026-10-08", "Desktop"), (144, 14, "add", "2026-10-09", "Mobile"), (145, 15, "add", "2026-10-09", "Desktop"), (146, 16, "checkout", "2026-10-10", "Mobile"), (147, 17, "add", "2026-10-10", "Tablet"), (148, 18, "add", "2026-10-11", "Mobile"), (149, 19, "checkout", "2026-10-11", "Smart TV"), (150, 20, "add", "2026-10-12", "Mobile"), (151, 21, "add", "2026-10-12", "Tablet"), (152, 22, "checkout", "2026-10-13", "Desktop"), (153, 23, "add", "2026-10-13", "Desktop"), (154, 24, "add", "2026-10-14", "Desktop"), (155, 25, "checkout", "2026-10-14", "Mobile"), (156, 26, "add", "2026-10-15", "Smart TV"), (157, 27, "add", "2026-10-15", "Smart TV"), (158, 28, "checkout", "2026-10-16", "Tablet"), (159, 29, "add", "2026-10-16", "Smart TV"), (160, 30, "add", "2026-10-17", "Mobile"), (161, 31, "checkout", "2026-10-17", "Tablet"), (162, 32, "add", "2026-10-18", "Mobile"), (163, 33, "add", "2026-10-18", "Desktop"), (164, 34, "checkout", "2026-10-19", "Desktop"), (165, 10, "add", "2026-10-19", "Mobile"), (166, 11, "add", "2026-10-20", "Tablet"), (167, 12, "checkout", "2026-10-20", "Desktop"), (168, 13, "add", "2026-10-21", "Desktop"), (169, 14, "add", "2026-10-21", "Mobile"), (170, 15, "checkout", "2026-10-22", "Desktop"), (171, 16, "add", "2026-10-22", "Mobile"), (172, 17, "add", "2026-10-23", "Tablet"), (173, 18, "checkout", "2026-10-23", "Mobile"), (174, 19, "add", "2026-10-24", "Smart TV"), (175, 20, "add", "2026-10-24", "Mobile"), (176, 21, "checkout", "2026-10-25", "Tablet"), (177, 22, "add", "2026-10-25", "Desktop"), (178, 23, "add", "2026-10-26", "Desktop"), (179, 24, "checkout", "2026-10-26", "Desktop"), (180, 25, "add", "2026-10-27", "Mobile"), (181, 26, "add", "2026-10-27", "Smart TV"), (182, 27, "checkout", "2026-10-28", "Smart TV"), (183, 28, "add", "2026-10-28", "Tablet"), (184, 29, "add", "2026-10-29", "Smart TV"), (185, 30, "checkout", "2026-10-29", "Mobile"), (186, 31, "add", "2026-10-30", "Tablet"), (187, 32, "add", "2026-10-30", "Mobile"), (188, 33, "checkout", "2026-10-31", "Desktop"), (189, 34, "add", "2026-11-01", "Desktop"), (190, 10, "add", "2026-11-01", "Mobile"), (191, 11, "checkout", "2026-11-02", "Tablet"), (192, 12, "add", "2026-11-02", "Desktop"), (193, 13, "add", "2026-11-03", "Desktop"), (194, 14, "checkout", "2026-11-03", "Mobile"), (195, 15, "add", "2026-11-04", "Desktop"), (196, 16, "add", "2026-11-04", "Mobile"), (197, 17, "checkout", "2026-11-05", "Tablet"), (198, 18, "add", "2026-11-05", "Mobile"), (199, 19, "add", "2026-11-06", "Smart TV"), (200, 20, "checkout", "2026-11-06", "Mobile"), (201, 21, "add", "2026-11-07", "Tablet"), (202, 22, "add", "2026-11-07", "Desktop"), (203, 23, "checkout", "2026-11-08", "Desktop"), (204, 24, "add", "2026-11-08", "Desktop"), (205, 25, "add", "2026-11-09", "Mobile"), (206, 26, "checkout", "2026-11-09", "Smart TV"), (207, 27, "add", "2026-11-10", "Smart TV"), (208, 28, "add", "2026-11-10", "Tablet"), (209, 29, "checkout", "2026-11-11", "Smart TV"), (210, 30, "add", "2026-11-11", "Mobile"), (211, 31, "add", "2026-11-12", "Tablet"), (212, 32, "checkout", "2026-11-12", "Mobile"), (213, 33, "add", "2026-11-13", "Desktop"), (214, 34, "add", "2026-11-13", "Desktop"), (215, 10, "checkout", "2026-11-14", "Mobile"), (216, 11, "add", "2026-11-14", "Tablet"), (217, 12, "add", "2026-11-15", "Desktop"), (218, 13, "checkout", "2026-11-15", "Desktop"), (219, 14, "add", "2026-11-16", "Mobile"), (220, 15, "add", "2026-11-16", "Desktop"), (221, 16, "checkout", "2026-11-17", "Mobile"), (222, 17, "add", "2026-11-17", "Tablet"), (223, 18, "add", "2026-11-18", "Mobile"), (224, 19, "checkout", "2026-11-18", "Smart TV"), (225, 20, "add", "2026-11-19", "Mobile"), (226, 21, "add", "2026-11-19", "Tablet"), (227, 22, "checkout", "2026-11-20", "Desktop"), (228, 23, "add", "2026-11-20", "Desktop"), (229, 24, "add", "2026-11-21", "Desktop"), (230, 25, "checkout", "2026-11-21", "Mobile"), (231, 26, "add", "2026-11-22", "Smart TV"), (232, 27, "add", "2026-11-22", "Smart TV"), (233, 28, "checkout", "2026-11-23", "Tablet"), (234, 29, "add", "2026-11-23", "Smart TV"), (235, 30, "add", "2026-11-24", "Mobile"), (236, 31, "checkout", "2026-11-24", "Tablet"), (237, 32, "add", "2026-11-25", "Mobile"), (238, 33, "add", "2026-11-25", "Desktop"), (239, 34, "checkout", "2026-11-26", "Desktop"), (240, 10, "add", "2026-11-26", "Mobile"), (241, 11, "add", "2026-11-27", "Tablet"), (242, 12, "checkout", "2026-11-27", "Desktop"), (243, 13, "add", "2026-11-28", "Desktop"), (244, 14, "add", "2026-11-28", "Mobile"), (245, 15, "checkout", "2026-11-29", "Desktop"), (246, 16, "add", "2026-11-29", "Mobile"), (247, 17, "add", "2026-11-30", "Tablet"), (248, 18, "checkout", "2026-11-30", "Mobile"), (249, 19, "add", "2026-12-01", "Smart TV"), (250, 20, "add", "2026-12-01", "Mobile"), (251, 21, "checkout", "2026-12-01", "Tablet"), (252, 22, "add", "2026-12-01", "Desktop")')

    # cur.execute('DELETE FROM users')

    # cur.execute('DELETE FROM user_activity')

    # cur.execute('DELETE FROM purchases')

    # cur.execute('DELETE FROM product_views')

    # cur.execute('DELETE FROM page_views')

    # cur.execute('DELETE FROM cart_actions')

    # cur.execute("""INSERT INTO purchases (user_id, product_id, quantity, total_price, purchase_date, device_category) VALUES (5119, 25, 2, 360, '2026-08-14', 'Mobile'), (5125, 11, 1, 600, '2026-08-19', 'Mobile'), (5136, 10, 1, 250, '2026-10-02', 'Desktop'), (5113, 31, 1, 500, '2026-10-15', 'Mobile'), (5123, 12, 1, 300, '2026-10-15', 'Mobile'), (5073, 33, 3, 75, '2026-10-21', 'Smart TV'), (5157, 24, 1, 130, '2026-11-06', 'Mobile'), (5195, 11, 3, 1800, '2026-11-09', 'Tablet'), (5101, 21, 1, 700, '2026-11-15', 'Tablet'), (5158, 16, 2, 80, '2026-11-17', 'Tablet'), (5074, 14, 1, 80, '2026-11-23', 'Mobile'), (5091, 28, 1, 300, '2026-11-26', 'Mobile'), (5175, 32, 3, 105, '2026-11-30', 'Tablet'), (5195, 26, 1, 950, '2026-11-30', 'Mobile'), (5129, 26, 3, 2850, '2026-12-10', 'Mobile'), (5199, 15, 1, 1200, '2026-12-18', 'Tablet'), (5170, 29, 1, 400, '2026-12-22', 'Smart TV'), (5206, 10, 1, 250, '2026-12-29', 'Mobile'), (5181, 32, 1, 35, '2027-01-01', 'Desktop'), (5223, 17, 1, 150, '2027-01-04', 'Tablet'), (5203, 14, 1, 80, '2027-01-07', 'Mobile'), (5073, 10, 1, 250, '2027-01-14', 'Desktop'), (5218, 16, 1, 40, '2027-01-18', 'Desktop'), (5188, 33, 1, 25, '2027-01-24', 'Smart TV'), (5185, 24, 2, 260, '2027-02-07', 'Desktop'), (5245, 25, 1, 180, '2027-02-21', 'Desktop'), (5200, 10, 1, 250, '2027-02-23', 'Desktop'), (5241, 15, 1, 1200, '2027-02-26', 'Desktop'), (5162, 29, 1, 400, '2027-03-18', 'Mobile'), (5290, 22, 1, 110, '2027-03-19', 'Desktop'), (5072, 14, 1, 80, '2027-03-22', 'Tablet'), (5261, 14, 1, 80, '2027-03-22', 'Smart TV'), (5271, 26, 1, 950, '2027-03-26', 'Mobile'), (5281, 23, 1, 80, '2027-04-02', 'Mobile'), (5232, 23, 1, 80, '2027-04-08', 'Mobile'), (5300, 32, 1, 35, '2027-04-12', 'Mobile'), (5324, 30, 3, 3300, '2027-04-12', 'Mobile'), (5116, 31, 1, 500, '2027-04-13', 'Mobile'), (5222, 34, 1, 350, '2027-04-16', 'Mobile'), (5313, 17, 2, 300, '2027-04-17', 'Mobile'), (5187, 13, 1, 450, '2027-04-23', 'Mobile'), (5153, 22, 2, 220, '2027-04-26', 'Desktop'), (5109, 14, 1, 80, '2027-04-27', 'Desktop'), (5308, 20, 1, 60, '2027-05-01', 'Mobile'), (5286, 24, 2, 260, '2027-05-01', 'Desktop'), (5267, 24, 2, 260, '2027-05-02', 'Tablet'), (5154, 11, 2, 1200, '2027-05-05', 'Tablet'), (5303, 24, 1, 130, '2027-05-06', 'Mobile'), (5211, 19, 1, 500, '2027-05-22', 'Tablet'), (5302, 15, 1, 1200, '2027-05-28', 'Desktop'), (5360, 18, 1, 900, '2027-05-28', 'Tablet'), (5301, 21, 1, 700, '2027-05-29', 'Mobile'), (5236, 24, 1, 130, '2027-05-31', 'Desktop'), (5329, 10, 1, 250, '2027-05-31', 'Desktop'), (5322, 23, 2, 160, '2027-05-31', 'Mobile')""")

    # cur.execute("INSERT INTO cart_actions (user_id, product_id, action, action_date, device_category) VALUES (5079, 34, 'add', '2026-06-29', 'Tablet'), (5079, 34, 'checkout', '2026-06-29', 'Tablet'), (5093, 18, 'add', '2026-07-19', 'Smart TV'), (5076, 24, 'add', '2026-07-20', 'Desktop'), (5076, 24, 'checkout', '2026-07-23', 'Desktop'), (5118, 23, 'add', '2026-08-05', 'Smart TV'), (5118, 23, 'checkout', '2026-08-06', 'Desktop'), (5119, 25, 'add', '2026-08-10', 'Mobile'), (5120, 11, 'add', '2026-08-10', 'Smart TV'), (5119, 25, 'checkout', '2026-08-13', 'Mobile'), (5125, 11, 'add', '2026-08-14', 'Mobile'), (5125, 11, 'checkout', '2026-08-19', 'Mobile'), (5110, 21, 'add', '2026-08-28', 'Tablet'), (5116, 28, 'add', '2026-09-13', 'Desktop'), (5116, 28, 'checkout', '2026-09-15', 'Desktop'), (5136, 11, 'add', '2026-09-21', 'Desktop'), (5136, 10, 'add', '2026-09-28', 'Desktop'), (5136, 10, 'checkout', '2026-10-02', 'Desktop'), (5148, 33, 'add', '2026-10-03', 'Desktop'), (5070, 29, 'add', '2026-10-05', 'Mobile'), (5113, 31, 'add', '2026-10-10', 'Mobile'), (5109, 22, 'add', '2026-10-11', 'Tablet'), (5109, 22, 'checkout', '2026-10-12', 'Tablet'), (5123, 12, 'add', '2026-10-13', 'Mobile'), (5091, 15, 'add', '2026-10-14', 'Desktop'), (5123, 12, 'checkout', '2026-10-15', 'Mobile'), (5113, 31, 'checkout', '2026-10-15', 'Mobile'), (5143, 27, 'add', '2026-10-16', 'Tablet'), (5069, 12, 'add', '2026-10-16', 'Desktop'), (5073, 33, 'add', '2026-10-20', 'Mobile'), (5073, 33, 'checkout', '2026-10-21', 'Smart TV'), (5136, 27, 'add', '2026-10-28', 'Smart TV'), (5082, 25, 'add', '2026-10-29', 'Mobile'), (5136, 27, 'checkout', '2026-10-30', 'Smart TV'), (5082, 25, 'checkout', '2026-11-01', 'Mobile'), (5157, 24, 'add', '2026-11-03', 'Mobile'), (5157, 24, 'checkout', '2026-11-05', 'Mobile'), (5195, 11, 'add', '2026-11-06', 'Mobile'), (5195, 11, 'checkout', '2026-11-09', 'Tablet'), (5158, 16, 'add', '2026-11-13', 'Tablet'), (5101, 21, 'add', '2026-11-14', 'Tablet'), (5101, 21, 'checkout', '2026-11-15', 'Tablet'), (5158, 16, 'checkout', '2026-11-17', 'Tablet'), (5086, 15, 'add', '2026-11-18', 'Mobile'), (5195, 10, 'add', '2026-11-20', 'Desktop'), (5108, 13, 'add', '2026-11-20', 'Tablet'), (5091, 28, 'add', '2026-11-21', 'Mobile'), (5074, 14, 'add', '2026-11-23', 'Mobile'), (5074, 14, 'checkout', '2026-11-23', 'Mobile'), (5161, 27, 'add', '2026-11-24', 'Mobile'), (5202, 14, 'add', '2026-11-25', 'Desktop'), (5136, 25, 'add', '2026-11-26', 'Smart TV'), (5195, 26, 'add', '2026-11-26', 'Mobile'), (5091, 28, 'checkout', '2026-11-26', 'Mobile'), (5136, 25, 'checkout', '2026-11-26', 'Smart TV'), (5172, 31, 'add', '2026-11-27', 'Mobile'), (5175, 32, 'add', '2026-11-28', 'Tablet'), (5172, 31, 'checkout', '2026-11-28', 'Tablet'), (5175, 32, 'checkout', '2026-11-30', 'Tablet'), (5195, 26, 'checkout', '2026-11-30', 'Mobile'), (5129, 26, 'add', '2026-12-07', 'Mobile'), (5129, 26, 'checkout', '2026-12-10', 'Mobile'), (5202, 32, 'add', '2026-12-14', 'Mobile'), (5094, 14, 'add', '2026-12-16', 'Desktop'), (5166, 17, 'add', '2026-12-17', 'Smart TV'), (5199, 15, 'add', '2026-12-17', 'Tablet'), (5170, 29, 'add', '2026-12-18', 'Smart TV'), (5199, 15, 'checkout', '2026-12-18', 'Tablet'), (5170, 29, 'checkout', '2026-12-22', 'Smart TV'), (5142, 29, 'add', '2026-12-26', 'Tablet'), (5206, 10, 'add', '2026-12-27', 'Mobile'), (5142, 29, 'checkout', '2026-12-27', 'Desktop'), (5236, 15, 'add', '2026-12-28', 'Mobile'), (5255, 33, 'add', '2026-12-28', 'Mobile'), (5206, 10, 'checkout', '2026-12-29', 'Mobile'), (5223, 17, 'add', '2026-12-30', 'Tablet'), (5180, 29, 'add', '2026-12-31', 'Desktop'), (5255, 33, 'checkout', '2026-12-31', 'Mobile'), (5181, 32, 'add', '2027-01-01', 'Mobile'), (5181, 32, 'checkout', '2027-01-01', 'Desktop'), (5208, 21, 'add', '2027-01-03', 'Desktop'), (5203, 14, 'add', '2027-01-04', 'Mobile'), (5223, 17, 'checkout', '2027-01-04', 'Tablet'), (5203, 14, 'checkout', '2027-01-07', 'Mobile'), (5208, 21, 'checkout', '2027-01-07', 'Desktop'), (5138, 30, 'add', '2027-01-08', 'Mobile'), (5073, 10, 'add', '2027-01-10', 'Desktop'), (5218, 16, 'add', '2027-01-13', 'Desktop'), (5241, 19, 'add', '2027-01-14', 'Smart TV'), (5222, 17, 'add', '2027-01-14', 'Mobile'), (5073, 10, 'checkout', '2027-01-14', 'Desktop'), (5218, 16, 'checkout', '2027-01-18', 'Desktop'), (5166, 21, 'add', '2027-01-19', 'Mobile'), (5095, 21, 'add', '2027-01-20', 'Mobile'), (5188, 33, 'add', '2027-01-22', 'Smart TV'), (5188, 33, 'checkout', '2027-01-23', 'Smart TV'), (5195, 34, 'add', '2027-01-27', 'Desktop'), (5147, 16, 'add', '2027-01-28', 'Mobile'), (5147, 16, 'checkout', '2027-01-29', 'Mobile'), (5206, 30, 'add', '2027-01-31', 'Tablet'), (5098, 26, 'add', '2027-02-02', 'Smart TV'), (5185, 24, 'add', '2027-02-04', 'Mobile'), (5218, 22, 'add', '2027-02-04', 'Mobile'), (5220, 30, 'add', '2027-02-04', 'Smart TV'), (5185, 24, 'checkout', '2027-02-06', 'Desktop'), (5252, 13, 'add', '2027-02-08', 'Mobile'), (5229, 29, 'add', '2027-02-11', 'Mobile'), (5085, 26, 'add', '2027-02-11', 'Mobile'), (5229, 29, 'checkout', '2027-02-11', 'Tablet'), (5243, 12, 'add', '2027-02-13', 'Mobile'), (5248, 14, 'add', '2027-02-14', 'Mobile'), (5224, 19, 'add', '2027-02-15', 'Tablet'), (5102, 20, 'add', '2027-02-15', 'Mobile'), (5085, 26, 'checkout', '2027-02-16', 'Mobile'), (5248, 14, 'checkout', '2027-02-16', 'Smart TV'), (5245, 25, 'add', '2027-02-20', 'Desktop'), (5245, 25, 'checkout', '2027-02-20', 'Desktop'), (5284, 28, 'add', '2027-02-22', 'Smart TV'), (5118, 31, 'add', '2027-02-22', 'Desktop'), (5281, 16, 'add', '2027-02-23', 'Mobile'), (5200, 10, 'add', '2027-02-23', 'Desktop'), (5241, 15, 'add', '2027-02-23', 'Mobile'), (5200, 10, 'checkout', '2027-02-23', 'Desktop'), (5241, 15, 'checkout', '2027-02-26', 'Desktop'), (5230, 17, 'add', '2027-02-28', 'Desktop'), (5139, 19, 'add', '2027-03-02', 'Desktop'), (5139, 19, 'checkout', '2027-03-04', 'Desktop'), (5232, 21, 'add', '2027-03-06', 'Mobile'), (5091, 17, 'add', '2027-03-08', 'Smart TV'), (5281, 13, 'add', '2027-03-10', 'Mobile'), (5238, 21, 'add', '2027-03-13', 'Desktop'), (5236, 17, 'add', '2027-03-15', 'Desktop'), (5242, 17, 'add', '2027-03-15', 'Mobile'), (5277, 34, 'add', '2027-03-15', 'Desktop'), (5260, 11, 'add', '2027-03-16', 'Desktop'), (5162, 29, 'add', '2027-03-17', 'Tablet'), (5277, 34, 'checkout', '2027-03-17', 'Tablet'), (5162, 29, 'checkout', '2027-03-17', 'Mobile'), (5149, 24, 'add', '2027-03-18', 'Desktop'), (5236, 17, 'checkout', '2027-03-18', 'Desktop'), (5242, 17, 'checkout', '2027-03-18', 'Desktop'), (5239, 25, 'add', '2027-03-19', 'Mobile'), (5261, 14, 'add', '2027-03-19', 'Smart TV'), (5290, 22, 'add', '2027-03-19', 'Desktop'), (5290, 22, 'checkout', '2027-03-19', 'Desktop'), (5072, 14, 'add', '2027-03-21', 'Tablet'), (5271, 26, 'add', '2027-03-21', 'Mobile'), (5072, 14, 'checkout', '2027-03-21', 'Tablet'), (5239, 25, 'checkout', '2027-03-22', 'Mobile'), (5261, 14, 'checkout', '2027-03-22', 'Smart TV'), (5281, 14, 'add', '2027-03-23', 'Smart TV'), (5281, 14, 'checkout', '2027-03-24', 'Smart TV'), (5289, 23, 'add', '2027-03-25', 'Mobile'), (5271, 26, 'checkout', '2027-03-25', 'Mobile'), (5219, 26, 'add', '2027-03-28', 'Smart TV'), (5160, 22, 'add', '2027-03-28', 'Mobile'), (5190, 21, 'add', '2027-03-29', 'Desktop'), (5102, 17, 'add', '2027-03-30', 'Mobile'), (5281, 23, 'add', '2027-03-31', 'Mobile'), (5190, 21, 'checkout', '2027-03-31', 'Desktop'), (5219, 26, 'checkout', '2027-03-31', 'Smart TV'), (5297, 15, 'add', '2027-04-01', 'Smart TV'), (5281, 23, 'checkout', '2027-04-02', 'Mobile'), (5076, 29, 'add', '2027-04-04', 'Desktop'), (5232, 23, 'add', '2027-04-05', 'Mobile'), (5179, 29, 'add', '2027-04-05', 'Tablet'), (5076, 29, 'checkout', '2027-04-05', 'Tablet'), (5232, 23, 'checkout', '2027-04-07', 'Mobile'), (5316, 17, 'add', '2027-04-08', 'Mobile'), (5229, 21, 'add', '2027-04-08', 'Desktop'), (5233, 26, 'add', '2027-04-08', 'Mobile'), (5229, 21, 'checkout', '2027-04-08', 'Mobile'), (5066, 23, 'add', '2027-04-09', 'Tablet'), (5238, 12, 'add', '2027-04-09', 'Mobile'), (5300, 32, 'add', '2027-04-09', 'Mobile'), (5116, 31, 'add', '2027-04-11', 'Mobile'), (5302, 13, 'add', '2027-04-11', 'Desktop'), (5281, 24, 'add', '2027-04-11', 'Desktop'), (5324, 30, 'add', '2027-04-12', 'Mobile'), (5288, 24, 'add', '2027-04-12', 'Tablet'), (5222, 34, 'add', '2027-04-12', 'Tablet'), (5105, 17, 'add', '2027-04-12', 'Mobile'), (5300, 32, 'checkout', '2027-04-12', 'Mobile'), (5116, 31, 'checkout', '2027-04-12', 'Mobile'), (5324, 30, 'checkout', '2027-04-12', 'Mobile'), (5298, 20, 'add', '2027-04-13', 'Mobile'), (5313, 17, 'add', '2027-04-13', 'Mobile'), (5302, 11, 'add', '2027-04-15', 'Mobile'), (5222, 34, 'checkout', '2027-04-15', 'Mobile'), (5262, 20, 'add', '2027-04-17', 'Smart TV'), (5166, 14, 'add', '2027-04-17', 'Mobile'), (5152, 28, 'add', '2027-04-17', 'Desktop'), (5313, 17, 'checkout', '2027-04-17', 'Mobile'), (5302, 11, 'checkout', '2027-04-17', 'Mobile'), (5278, 32, 'add', '2027-04-18', 'Tablet'), (5152, 28, 'checkout', '2027-04-18', 'Mobile'), (5231, 15, 'add', '2027-04-19', 'Desktop'), (5332, 33, 'add', '2027-04-21', 'Mobile'), (5282, 33, 'add', '2027-04-21', 'Mobile'), (5110, 19, 'add', '2027-04-22', 'Desktop'), (5275, 11, 'add', '2027-04-22', 'Mobile'), (5187, 13, 'add', '2027-04-22', 'Mobile'), (5151, 26, 'add', '2027-04-23', 'Tablet'), (5314, 34, 'add', '2027-04-23', 'Mobile'), (5187, 13, 'checkout', '2027-04-23', 'Mobile'), (5153, 22, 'add', '2027-04-24', 'Desktop'), (5330, 18, 'add', '2027-04-24', 'Smart TV'), (5321, 22, 'add', '2027-04-24', 'Mobile'), (5290, 12, 'add', '2027-04-24', 'Desktop'), (5303, 27, 'add', '2027-04-26', 'Mobile'), (5109, 14, 'add', '2027-04-26', 'Desktop'), (5153, 22, 'checkout', '2027-04-26', 'Desktop'), (5109, 14, 'checkout', '2027-04-26', 'Desktop'), (5327, 25, 'add', '2027-04-27', 'Tablet'), (5314, 34, 'checkout', '2027-04-28', 'Mobile'), (5319, 13, 'add', '2027-04-29', 'Mobile'), (5335, 18, 'add', '2027-04-30', 'Mobile'), (5308, 20, 'add', '2027-04-30', 'Mobile'), (5286, 24, 'add', '2027-04-30', 'Desktop'), (5267, 24, 'add', '2027-04-30', 'Tablet'), (5308, 20, 'checkout', '2027-04-30', 'Mobile'), (5251, 18, 'add', '2027-05-01', 'Desktop'), (5204, 33, 'add', '2027-05-01', 'Tablet'), (5286, 24, 'checkout', '2027-05-01', 'Desktop'), (5315, 15, 'add', '2027-05-02', 'Mobile'), (5298, 10, 'add', '2027-05-02', 'Mobile'), (5251, 18, 'checkout', '2027-05-02', 'Desktop'), (5267, 24, 'checkout', '2027-05-02', 'Tablet'), (5177, 28, 'add', '2027-05-03', 'Smart TV'), (5154, 11, 'add', '2027-05-05', 'Tablet'), (5303, 24, 'add', '2027-05-05', 'Mobile'), (5154, 11, 'checkout', '2027-05-05', 'Tablet'), (5303, 24, 'checkout', '2027-05-06', 'Mobile'), (5298, 10, 'checkout', '2027-05-06', 'Mobile'), (5195, 14, 'add', '2027-05-07', 'Tablet'), (5113, 31, 'add', '2027-05-08', 'Desktop'), (5307, 29, 'add', '2027-05-09', 'Desktop'), (5284, 19, 'add', '2027-05-11', 'Mobile'), (5317, 10, 'add', '2027-05-11', 'Desktop'), (5113, 31, 'checkout', '2027-05-12', 'Desktop'), (5228, 21, 'add', '2027-05-13', 'Desktop'), (5337, 32, 'add', '2027-05-13', 'Mobile'), (5210, 15, 'add', '2027-05-13', 'Mobile'), (5284, 19, 'checkout', '2027-05-13', 'Mobile'), (5338, 34, 'add', '2027-05-15', 'Tablet'), (5228, 21, 'checkout', '2027-05-15', 'Desktop'), (5266, 22, 'add', '2027-05-17', 'Mobile'), (5330, 27, 'add', '2027-05-17', 'Desktop'), (5089, 11, 'add', '2027-05-19', 'Mobile'), (5336, 34, 'add', '2027-05-20', 'Mobile'), (5330, 26, 'add', '2027-05-20', 'Smart TV'), (5211, 19, 'add', '2027-05-20', 'Tablet'), (5330, 26, 'checkout', '2027-05-20', 'Desktop'), (5345, 22, 'add', '2027-05-21', 'Mobile'), (5211, 19, 'checkout', '2027-05-21', 'Tablet'), (5095, 22, 'add', '2027-05-22', 'Mobile'), (5356, 24, 'add', '2027-05-22', 'Tablet'), (5261, 26, 'add', '2027-05-24', 'Tablet'), (5350, 25, 'add', '2027-05-24', 'Smart TV'), (5326, 20, 'add', '2027-05-24', 'Mobile'), (5285, 16, 'add', '2027-05-24', 'Tablet'), (5347, 17, 'add', '2027-05-24', 'Mobile'), (5344, 30, 'add', '2027-05-25', 'Mobile'), (5279, 10, 'add', '2027-05-25', 'Smart TV'), (5343, 15, 'add', '2027-05-25', 'Mobile'), (5360, 18, 'add', '2027-05-25', 'Tablet'), (5301, 21, 'add', '2027-05-25', 'Mobile'), (5322, 23, 'add', '2027-05-26', 'Mobile'), (5279, 10, 'checkout', '2027-05-26', 'Smart TV'), (5350, 25, 'checkout', '2027-05-27', 'Smart TV'), (5302, 15, 'add', '2027-05-28', 'Desktop'), (5302, 15, 'checkout', '2027-05-28', 'Desktop'), (5261, 26, 'checkout', '2027-05-28', 'Tablet'), (5360, 18, 'checkout', '2027-05-28', 'Tablet'), (5236, 24, 'add', '2027-05-29', 'Smart TV'), (5339, 26, 'add', '2027-05-29', 'Smart TV'), (5329, 10, 'add', '2027-05-29', 'Desktop'), (5301, 21, 'checkout', '2027-05-29', 'Mobile'), (5318, 13, 'add', '2027-05-30', 'Desktop'), (5361, 17, 'add', '2027-05-30', 'Mobile'), (5363, 16, 'add', '2027-05-30', 'Tablet'), (5359, 17, 'add', '2027-05-30', 'Desktop'), (5339, 13, 'add', '2027-05-30', 'Desktop'), (5322, 23, 'checkout', '2027-05-30', 'Mobile'), (5236, 24, 'checkout', '2027-05-30', 'Desktop'), (5364, 10, 'add', '2027-05-31', 'Tablet'), (5361, 17, 'add', '2027-05-31', 'Desktop'), (5365, 22, 'add', '2027-05-31', 'Smart TV'), (5365, 29, 'add', '2027-05-31', 'Desktop'), (5332, 16, 'add', '2027-05-31', 'Tablet'), (5355, 15, 'add', '2027-05-31', 'Mobile'), (5121, 10, 'add', '2027-05-31', 'Tablet'), (5339, 26, 'checkout', '2027-05-31', 'Smart TV'), (5365, 22, 'checkout', '2027-05-31', 'Tablet'), (5329, 10, 'checkout', '2027-05-31', 'Desktop'), (5318, 13, 'checkout', '2027-05-31', 'Desktop'), (5355, 15, 'checkout', '2027-05-31', 'Desktop'), (5361, 17, 'checkout', '2027-05-31', 'Mobile'), (5359, 17, 'checkout', '2027-05-31', 'Desktop'), (5363, 16, 'checkout', '2027-05-31', 'Tablet')")

    # cur.execute('INSERT INTO page_views (user_id, page_title, view_date) VALUES (5182, "Home", "2026-12-16"), (5130, "Contact", "2027-03-25"), (5203, "Account", "2027-03-23"), (5070, "Checkout", "2026-07-09"), (5181, "Wishlist", "2027-02-24"), (5295, "Support", "2027-05-07"), (5236, "Orders", "2027-03-21"), (5277, "Best Sellers", "2027-04-26"), (5211, "Account", "2027-05-02"), (5229, "Catalog", "2026-12-25"), (5153, "Cart", "2027-01-09"), (5291, "Checkout", "2027-03-25"), (5140, "Wishlist", "2026-11-19"), (5197, "Best Sellers", "2027-04-07"), (5131, "New Arrivals", "2026-11-23"), (5261, "Shipping & Returns", "2027-04-06"), (5357, "About Us", "2027-05-27"), (5270, "Checkout", "2027-04-30"), (5292, "New Arrivals", "2027-04-01"), (5218, "Wishlist", "2027-01-20"), (5333, "Cart", "2027-04-26"), (5105, "New Arrivals", "2026-09-15"), (5169, "Cart", "2027-01-17"), (5288, "New Arrivals", "2027-02-27"), (5174, "Account", "2027-01-28"), (5351, "Orders", "2027-05-18"), (5164, "Checkout", "2027-04-14"), (5262, "Shipping & Returns", "2027-02-14"), (5333, "Best Sellers", "2027-05-16"), (5216, "Home", "2027-02-11"), (5332, "Wishlist", "2027-05-16"), (5216, "Wishlist", "2027-03-07"), (5131, "FAQ", "2026-12-10"), (5146, "Contact", "2027-02-05"), (5072, "Support", "2026-06-13"), (5334, "Cart", "2027-05-05"), (5203, "About Us", "2027-02-01"), (5168, "About Us", "2027-05-11"), (5245, "Account", "2027-05-13"), (5093, "Account", "2027-02-25"), (5348, "Best Sellers", "2027-05-13"), (5091, "Account", "2027-05-24"), (5216, "Best Sellers", "2027-04-17"), (5138, "Deals", "2027-02-13"), (5168, "Shipping & Returns", "2027-04-22"), (5070, "Shipping & Returns", "2027-05-25"), (5082, "Support", "2027-01-17"), (5117, "Shipping & Returns", "2026-08-23"), (5175, "Checkout", "2027-05-01"), (5086, "New Arrivals", "2027-01-09"), (5342, "Cart", "2027-05-21"), (5116, "Checkout", "2027-03-10"), (5152, "Contact", "2027-05-17"), (5264, "Account", "2027-05-27"), (5203, "Orders", "2027-05-27"), (5302, "Contact", "2027-03-18"), (5262, "Orders", "2027-03-23"), (5253, "Catalog", "2027-03-02"), (5288, "Wishlist", "2027-04-08"), (5324, "Support", "2027-05-23"), (5262, "Best Sellers", "2027-04-17"), (5249, "About Us", "2027-01-09"), (5108, "New Arrivals", "2026-09-09"), (5184, "FAQ", "2027-01-07"), (5328, "Orders", "2027-05-25"), (5138, "Checkout", "2027-01-01"), (5126, "New Arrivals", "2027-04-05"), (5257, "Checkout", "2027-03-17"), (5104, "New Arrivals", "2027-01-06"), (5299, "FAQ", "2027-05-13"), (5306, "About Us", "2027-05-14"), (5074, "Cart", "2026-07-09"), (5129, "FAQ", "2026-11-24"), (5155, "Home", "2026-12-27"), (5144, "Home", "2026-10-03"), (5171, "FAQ", "2027-05-08"), (5312, "Home", "2027-04-12"), (5099, "Checkout", "2026-12-25"), (5324, "FAQ", "2027-05-18"), (5321, "Checkout", "2027-04-15"), (5171, "Contact", "2027-03-18"), (5198, "Cart", "2027-01-18"), (5228, "Support", "2027-01-01"), (5205, "Orders", "2027-04-07"), (5328, "Shipping & Returns", "2027-04-17"), (5148, "Best Sellers", "2027-03-16"), (5085, "FAQ", "2027-04-24"), (5240, "Best Sellers", "2027-03-10"), (5146, "New Arrivals", "2027-05-10"), (5350, "Checkout", "2027-05-26"), (5309, "Wishlist", "2027-05-10"), (5294, "Cart", "2027-05-16"), (5186, "New Arrivals", "2026-11-13"), (5109, "Support", "2027-01-19"), (5229, "Checkout", "2026-12-25"), (5294, "Orders", "2027-04-23"), (5221, "Cart", "2027-04-23"), (5107, "Account", "2026-08-24"), (5122, "Shipping & Returns", "2026-11-21"), (5186, "Catalog", "2026-11-05"), (5115, "Account", "2026-10-20"), (5145, "About Us", "2027-01-23"), (5121, "Wishlist", "2027-03-30"), (5182, "Contact", "2027-02-24"), (5269, "Account", "2027-02-21"), (5231, "Shipping & Returns", "2027-05-18"), (5282, "Account", "2027-03-04"), (5084, "New Arrivals", "2026-08-19"), (5237, "Contact", "2027-03-07"), (5222, "About Us", "2027-01-15"), (5261, "Wishlist", "2027-05-18"), (5274, "About Us", "2027-04-10"), (5082, "Catalog", "2027-02-11"), (5137, "New Arrivals", "2026-12-06"), (5189, "FAQ", "2027-04-16"), (5249, "New Arrivals", "2027-04-22"), (5239, "Shipping & Returns", "2027-05-18"), (5206, "Contact", "2026-12-24"), (5164, "Account", "2027-05-29"), (5329, "Cart", "2027-05-02"), (5338, "Contact", "2027-05-08"), (5126, "Home", "2026-10-10"), (5104, "Deals", "2027-03-28"), (5305, "Deals", "2027-05-11"), (5261, "Deals", "2027-05-23"), (5314, "Deals", "2027-03-30"), (5364, "Wishlist", "2027-05-30"), (5192, "Contact", "2026-12-30"), (5156, "New Arrivals", "2027-03-18"), (5159, "Account", "2026-11-07"), (5174, "Deals", "2027-03-03"), (5248, "Catalog", "2027-04-06"), (5315, "New Arrivals", "2027-05-06"), (5331, "FAQ", "2027-04-24"), (5269, "Contact", "2027-04-17"), (5200, "Account", "2027-05-05"), (5216, "Home", "2026-12-16"), (5312, "Orders", "2027-04-13"), (5286, "Account", "2027-02-25"), (5216, "Checkout", "2027-01-09"), (5269, "Best Sellers", "2027-04-27"), (5319, "Cart", "2027-05-26"), (5266, "Wishlist", "2027-03-10"), (5204, "Shipping & Returns", "2027-03-16"), (5143, "FAQ", "2027-04-14"), (5111, "Shipping & Returns", "2026-12-24"), (5246, "Support", "2027-05-07"), (5288, "Support", "2027-05-09"), (5081, "Catalog", "2026-07-10"), (5304, "Support", "2027-03-21"), (5068, "New Arrivals", "2026-12-26"), (5308, "Shipping & Returns", "2027-05-04"), (5167, "Best Sellers", "2026-11-27"), (5219, "Best Sellers", "2027-02-25"), (5191, "FAQ", "2026-11-02"), (5112, "FAQ", "2026-11-25"), (5158, "New Arrivals", "2027-02-22"), (5287, "Contact", "2027-04-20"), (5238, "Support", "2027-01-15"), (5132, "Orders", "2026-12-11"), (5200, "Home", "2027-05-29"), (5247, "Wishlist", "2027-03-22"), (5139, "Shipping & Returns", "2027-03-01"), (5202, "Support", "2027-01-02"), (5215, "Best Sellers", "2027-01-25"), (5285, "Deals", "2027-03-10"), (5219, "Orders", "2027-03-20"), (5116, "Wishlist", "2026-11-09"), (5291, "Wishlist", "2027-03-14"), (5143, "Orders", "2027-01-22"), (5112, "Shipping & Returns", "2026-08-09"), (5247, "FAQ", "2027-01-20"), (5070, "Catalog", "2027-02-18"), (5310, "Account", "2027-05-23"), (5157, "Deals", "2027-01-14"), (5225, "Orders", "2027-05-03"), (5323, "Home", "2027-05-13"), (5067, "Catalog", "2027-02-07"), (5150, "Checkout", "2026-10-16"), (5205, "Shipping & Returns", "2027-03-18"), (5071, "Home", "2026-09-09"), (5292, "About Us", "2027-03-04"), (5314, "About Us", "2027-05-16"), (5305, "Catalog", "2027-05-15"), (5297, "Wishlist", "2027-05-07"), (5122, "Deals", "2027-02-19"), (5349, "Checkout", "2027-05-29"), (5189, "Deals", "2027-05-12"), (5314, "Wishlist", "2027-05-28"), (5173, "Orders", "2026-10-30"), (5097, "Support", "2026-09-30"), (5111, "About Us", "2026-10-08"), (5147, "Shipping & Returns", "2027-02-25"), (5093, "New Arrivals", "2027-05-07"), (5362, "Deals", "2027-05-31"), (5198, "About Us", "2027-02-18"), (5310, "Contact", "2027-05-18"), (5089, "Account", "2026-09-06"), (5322, "Wishlist", "2027-04-08"), (5117, "Catalog", "2026-09-12"), (5123, "Account", "2027-01-28"), (5320, "About Us", "2027-04-29"), (5125, "Wishlist", "2027-03-25"), (5253, "Orders", "2027-05-09"), (5186, "Checkout", "2027-02-26"), (5264, "Wishlist", "2027-05-07"), (5221, "Support", "2027-01-18"), (5289, "New Arrivals", "2027-04-29"), (5213, "Home", "2027-04-15"), (5240, "Wishlist", "2027-03-15"), (5344, "Orders", "2027-05-27"), (5201, "About Us", "2027-01-04"), (5164, "Wishlist", "2027-03-31"), (5173, "Orders", "2026-10-14"), (5348, "Support", "2027-05-12"), (5157, "Best Sellers", "2027-01-14"), (5084, "Checkout", "2026-08-26"), (5178, "Cart", "2026-11-24"), (5199, "Wishlist", "2027-05-08"), (5287, "Orders", "2027-04-01"), (5316, "About Us", "2027-04-13"), (5242, "Shipping & Returns", "2027-01-15"), (5083, "New Arrivals", "2027-02-16"), (5280, "Support", "2027-02-25"), (5284, "Cart", "2027-05-12"), (5130, "New Arrivals", "2027-05-26"), (5181, "Shipping & Returns", "2027-05-27"), (5175, "FAQ", "2026-11-29"), (5342, "Shipping & Returns", "2027-05-27"), (5179, "Shipping & Returns", "2026-11-19"), (5299, "Shipping & Returns", "2027-05-18"), (5240, "Deals", "2027-05-31"), (5144, "Shipping & Returns", "2026-11-23"), (5141, "Checkout", "2026-12-03"), (5209, "Shipping & Returns", "2027-04-16"), (5216, "Home", "2027-04-04"), (5362, "Cart", "2027-05-27"), (5178, "Deals", "2027-03-23"), (5171, "Home", "2026-12-24"), (5073, "Orders", "2027-01-21"), (5237, "Checkout", "2027-01-20"), (5309, "Shipping & Returns", "2027-05-24"), (5251, "Checkout", "2027-03-12"), (5349, "Support", "2027-05-15"), (5167, "Wishlist", "2027-01-02"), (5214, "Orders", "2026-12-20"), (5130, "Shipping & Returns", "2027-03-19"), (5236, "Best Sellers", "2027-03-16"), (5267, "Shipping & Returns", "2027-05-14"), (5091, "Catalog", "2026-10-05")')

    # cur.execute('INSERT INTO product_views (user_id, product_id, view_date, device_category) VALUES (5191, 31, "2026-11-19", "Mobile"), (5252, 17, "2027-03-28", "Tablet"), (5231, 24, "2026-12-23", "Mobile"), (5160, 28, "2027-05-17", "Mobile"), (5293, 22, "2027-04-06", "Mobile"), (5182, 28, "2026-11-24", "Mobile"), (5075, 23, "2026-08-04", "Smart TV"), (5117, 17, "2027-01-28", "Tablet"), (5143, 25, "2027-05-20", "Desktop"), (5192, 11, "2027-03-09", "Smart TV"), (5266, 18, "2027-02-17", "Tablet"), (5276, 13, "2027-03-18", "Desktop"), (5136, 23, "2026-11-21", "Mobile"), (5333, 13, "2027-05-08", "Mobile"), (5312, 27, "2027-04-24", "Mobile"), (5293, 29, "2027-03-18", "Desktop"), (5121, 26, "2027-02-11", "Mobile"), (5235, 12, "2027-05-28", "Mobile"), (5104, 30, "2027-05-09", "Mobile"), (5122, 19, "2026-10-23", "Mobile"), (5226, 32, "2027-05-29", "Desktop"), (5243, 33, "2027-04-10", "Tablet"), (5267, 19, "2027-05-04", "Desktop"), (5216, 21, "2026-12-09", "Desktop"), (5361, 33, "2027-05-28", "Mobile"), (5257, 31, "2027-05-31", "Mobile"), (5108, 25, "2026-09-04", "Desktop"), (5140, 11, "2027-02-15", "Mobile"), (5291, 24, "2027-05-29", "Mobile"), (5268, 18, "2027-03-07", "Mobile"), (5141, 33, "2027-04-30", "Mobile"), (5302, 27, "2027-05-02", "Mobile"), (5170, 16, "2027-02-06", "Desktop"), (5075, 26, "2027-01-15", "Tablet"), (5112, 30, "2027-03-20", "Mobile"), (5189, 24, "2027-04-01", "Smart TV"), (5284, 19, "2027-04-03", "Desktop"), (5277, 32, "2027-05-24", "Mobile"), (5070, 16, "2026-08-02", "Mobile"), (5108, 26, "2026-08-03", "Tablet"), (5252, 25, "2027-05-31", "Desktop"), (5354, 21, "2027-05-27", "Smart TV"), (5196, 23, "2027-01-25", "Desktop"), (5153, 33, "2027-04-12", "Mobile"), (5169, 29, "2026-12-20", "Tablet"), (5346, 33, "2027-05-12", "Mobile"), (5268, 10, "2027-04-14", "Desktop"), (5118, 30, "2027-05-06", "Mobile"), (5198, 18, "2027-03-17", "Mobile"), (5347, 16, "2027-05-31", "Mobile"), (5276, 11, "2027-03-10", "Mobile"), (5069, 30, "2026-08-08", "Desktop"), (5087, 19, "2026-12-26", "Mobile"), (5365, 23, "2027-05-31", "Desktop"), (5265, 13, "2027-05-06", "Desktop"), (5299, 25, "2027-03-22", "Tablet"), (5246, 28, "2027-01-08", "Desktop"), (5209, 29, "2027-05-10", "Desktop"), (5068, 29, "2027-01-11", "Desktop"), (5321, 15, "2027-04-18", "Desktop"), (5319, 25, "2027-05-12", "Mobile"), (5346, 19, "2027-05-14", "Mobile"), (5285, 28, "2027-05-23", "Mobile"), (5331, 20, "2027-04-25", "Desktop"), (5080, 23, "2027-01-22", "Tablet"), (5068, 12, "2027-05-02", "Tablet"), (5068, 19, "2026-07-25", "Desktop"), (5365, 25, "2027-05-31", "Mobile"), (5350, 16, "2027-05-29", "Desktop"), (5265, 13, "2027-03-18", "Mobile"), (5337, 18, "2027-05-01", "Desktop"), (5290, 28, "2027-03-03", "Desktop"), (5314, 33, "2027-04-17", "Tablet"), (5193, 14, "2027-02-01", "Mobile"), (5159, 30, "2027-02-28", "Tablet"), (5140, 26, "2026-11-01", "Smart TV"), (5280, 21, "2027-04-29", "Mobile"), (5102, 28, "2026-10-23", "Desktop"), (5355, 12, "2027-05-29", "Mobile"), (5256, 10, "2027-03-05", "Mobile"), (5297, 19, "2027-04-12", "Mobile"), (5242, 10, "2027-03-16", "Mobile"), (5309, 24, "2027-04-14", "Smart TV"), (5153, 29, "2027-01-20", "Desktop"), (5075, 18, "2026-10-15", "Tablet"), (5249, 10, "2027-02-27", "Desktop"), (5129, 30, "2026-11-16", "Mobile"), (5119, 16, "2027-02-04", "Mobile"), (5152, 27, "2027-01-26", "Mobile"), (5105, 14, "2026-11-30", "Mobile"), (5308, 30, "2027-03-30", "Desktop"), (5100, 24, "2026-12-19", "Smart TV"), (5330, 25, "2027-05-21", "Smart TV"), (5066, 21, "2026-10-13", "Desktop"), (5262, 13, "2027-03-24", "Desktop"), (5264, 28, "2027-03-27", "Smart TV"), (5224, 34, "2027-03-17", "Tablet"), (5358, 27, "2027-05-22", "Mobile"), (5158, 10, "2027-01-10", "Mobile"), (5299, 22, "2027-05-16", "Desktop"), (5083, 25, "2027-05-04", "Tablet"), (5128, 29, "2026-12-25", "Desktop"), (5176, 13, "2026-10-30", "Mobile"), (5075, 23, "2027-01-16", "Desktop"), (5197, 18, "2027-03-19", "Desktop"), (5194, 14, "2027-04-01", "Tablet"), (5163, 26, "2026-12-11", "Mobile"), (5261, 18, "2027-03-24", "Desktop"), (5265, 26, "2027-03-27", "Smart TV"), (5196, 17, "2027-01-17", "Mobile"), (5365, 16, "2027-05-31", "Smart TV"), (5084, 14, "2026-07-11", "Desktop"), (5122, 26, "2027-05-25", "Tablet"), (5171, 18, "2027-05-30", "Desktop"), (5273, 23, "2027-03-27", "Mobile"), (5272, 30, "2027-04-26", "Smart TV"), (5326, 28, "2027-05-04", "Desktop"), (5316, 28, "2027-04-15", "Desktop"), (5085, 33, "2026-07-31", "Mobile"), (5188, 17, "2027-04-02", "Desktop"), (5219, 10, "2026-12-06", "Desktop"), (5339, 13, "2027-05-25", "Mobile"), (5258, 15, "2027-03-24", "Desktop"), (5096, 26, "2026-11-04", "Desktop"), (5228, 34, "2027-04-15", "Tablet"), (5301, 17, "2027-05-30", "Tablet"), (5363, 15, "2027-05-29", "Mobile"), (5137, 20, "2027-03-19", "Mobile"), (5331, 23, "2027-05-06", "Desktop"), (5303, 33, "2027-03-17", "Desktop"), (5082, 22, "2026-12-24", "Desktop"), (5278, 14, "2027-04-27", "Mobile"), (5299, 10, "2027-05-17", "Smart TV"), (5066, 21, "2027-01-17", "Smart TV"), (5348, 22, "2027-05-16", "Smart TV"), (5113, 29, "2026-11-08", "Mobile"), (5108, 28, "2026-08-28", "Desktop"), (5086, 19, "2027-01-10", "Mobile"), (5250, 23, "2027-04-14", "Desktop"), (5203, 27, "2027-05-22", "Mobile"), (5193, 24, "2027-01-07", "Mobile"), (5116, 22, "2027-05-08", "Desktop"), (5086, 26, "2026-07-12", "Tablet"), (5322, 31, "2027-04-20", "Desktop"), (5294, 33, "2027-05-21", "Desktop"), (5249, 21, "2027-04-13", "Mobile"), (5247, 10, "2027-02-03", "Smart TV"), (5356, 27, "2027-05-21", "Mobile"), (5260, 14, "2027-03-01", "Desktop"), (5083, 29, "2027-04-24", "Mobile"), (5144, 13, "2027-01-31", "Mobile"), (5138, 20, "2027-02-20", "Desktop"), (5080, 24, "2026-09-22", "Mobile"), (5167, 34, "2026-10-09", "Desktop"), (5280, 20, "2027-05-11", "Smart TV"), (5199, 24, "2027-03-02", "Mobile"), (5118, 20, "2026-09-26", "Desktop"), (5192, 30, "2027-05-18", "Tablet"), (5313, 22, "2027-04-22", "Mobile"), (5338, 29, "2027-05-19", "Smart TV"), (5130, 14, "2027-02-07", "Tablet"), (5070, 10, "2026-07-01", "Mobile"), (5218, 27, "2027-03-31", "Tablet"), (5364, 30, "2027-05-30", "Mobile"), (5095, 13, "2026-11-29", "Desktop"), (5257, 18, "2027-05-13", "Desktop"), (5227, 15, "2027-05-07", "Desktop"), (5197, 18, "2027-03-02", "Mobile"), (5304, 12, "2027-04-19", "Mobile"), (5253, 27, "2027-01-19", "Mobile"), (5148, 31, "2026-12-16", "Tablet"), (5299, 34, "2027-04-22", "Smart TV"), (5183, 21, "2027-01-23", "Mobile"), (5205, 20, "2026-11-25", "Tablet"), (5203, 26, "2027-03-26", "Desktop"), (5318, 30, "2027-04-07", "Mobile"), (5240, 29, "2027-03-20", "Desktop"), (5186, 17, "2026-11-20", "Mobile"), (5171, 11, "2026-12-07", "Mobile"), (5088, 19, "2026-07-13", "Mobile"), (5100, 34, "2027-05-29", "Desktop"), (5295, 20, "2027-03-27", "Desktop"), (5331, 26, "2027-05-22", "Tablet"), (5305, 29, "2027-04-08", "Smart TV"), (5314, 12, "2027-04-29", "Tablet"), (5320, 16, "2027-04-21", "Mobile"), (5222, 10, "2026-12-26", "Desktop"), (5355, 13, "2027-05-18", "Mobile"), (5139, 11, "2026-12-21", "Tablet"), (5130, 28, "2027-01-20", "Mobile"), (5233, 32, "2027-03-14", "Desktop"), (5326, 25, "2027-05-27", "Mobile"), (5138, 11, "2026-12-21", "Mobile"), (5282, 34, "2027-05-10", "Desktop"), (5102, 27, "2027-03-02", "Tablet"), (5247, 25, "2027-01-24", "Tablet"), (5078, 13, "2026-11-14", "Mobile"), (5267, 27, "2027-02-04", "Smart TV"), (5153, 20, "2026-10-30", "Mobile"), (5163, 15, "2026-10-24", "Tablet"), (5127, 11, "2026-08-29", "Tablet"), (5354, 19, "2027-05-24", "Desktop"), (5355, 13, "2027-05-18", "Mobile"), (5183, 14, "2027-02-16", "Smart TV"), (5297, 23, "2027-04-21", "Desktop"), (5236, 14, "2027-01-14", "Desktop"), (5269, 11, "2027-03-19", "Mobile"), (5249, 32, "2027-02-23", "Desktop"), (5150, 21, "2026-12-09", "Mobile"), (5173, 21, "2026-12-22", "Mobile"), (5148, 29, "2027-02-07", "Mobile"), (5343, 28, "2027-05-08", "Mobile"), (5068, 28, "2027-03-10", "Tablet"), (5313, 32, "2027-05-13", "Smart TV"), (5066, 33, "2026-07-12", "Smart TV"), (5117, 31, "2026-09-30", "Mobile"), (5125, 17, "2026-12-01", "Smart TV"), (5174, 29, "2027-05-17", "Desktop"), (5343, 21, "2027-05-31", "Mobile"), (5341, 25, "2027-05-10", "Desktop"), (5149, 34, "2026-12-24", "Mobile"), (5342, 13, "2027-05-07", "Tablet"), (5346, 33, "2027-05-11", "Desktop"), (5069, 14, "2026-07-03", "Mobile"), (5293, 15, "2027-05-30", "Desktop"), (5322, 12, "2027-05-10", "Smart TV"), (5074, 18, "2026-08-16", "Mobile"), (5224, 32, "2027-02-18", "Desktop"), (5244, 28, "2027-03-30", "Mobile"), (5252, 32, "2027-03-29", "Smart TV"), (5260, 33, "2027-03-15", "Desktop"), (5169, 15, "2027-04-03", "Tablet"), (5324, 11, "2027-05-18", "Smart TV"), (5111, 13, "2027-02-25", "Mobile"), (5095, 30, "2026-10-15", "Mobile"), (5334, 12, "2027-05-23", "Tablet"), (5185, 34, "2026-12-22", "Desktop"), (5338, 16, "2027-05-07", "Tablet"), (5273, 16, "2027-02-10", "Tablet"), (5214, 20, "2027-04-09", "Smart TV"), (5131, 15, "2026-10-03", "Desktop"), (5356, 32, "2027-05-27", "Mobile"), (5277, 21, "2027-03-02", "Mobile"), (5127, 20, "2027-03-29", "Mobile"), (5187, 20, "2027-04-01", "Tablet"), (5199, 27, "2027-04-16", "Mobile"), (5314, 25, "2027-05-20", "Mobile"), (5341, 22, "2027-05-01", "Mobile"), (5153, 25, "2027-03-28", "Tablet"), (5281, 10, "2027-03-17", "Tablet")')

    # cur.execute("""INSERT INTO purchases (user_id, product_id, quantity, total_price, purchase_date, device_category) VALUES (5066, 27, 1, 220.00, '2027-05-29', 'Smart TV'), (5067, 10, 1, 250.00, '2027-05-10', 'Mobile'), (5068, 34, 1, 350.00, '2027-01-07', 'Smart TV'), (5069, 10, 1, 250.00, '2026-12-03', 'Desktop'), (5070, 31, 1, 500.00, '2027-04-21', 'Desktop'), (5071, 17, 1, 150.00, '2027-04-18', 'Desktop'), (5072, 33, 2, 50.00, '2027-02-25', 'Tablet'), (5073, 18, 2, 1800.00, '2026-07-17', 'Tablet'), (5074, 32, 1, 35.00, '2027-04-12', 'Smart TV'), (5075, 12, 1, 300.00, '2026-12-26', 'Desktop'), (5076, 14, 2, 160.00, '2026-07-24', 'Desktop'), (5077, 27, 1, 220.00, '2026-10-27', 'Mobile'), (5078, 23, 3, 240.00, '2027-03-24', 'Mobile'), (5079, 19, 3, 1500.00, '2026-07-24', 'Desktop'), (5080, 22, 1, 110.00, '2027-04-18', 'Desktop'), (5081, 25, 1, 180.00, '2026-10-29', 'Desktop'), (5082, 11, 1, 600.00, '2026-07-28', 'Desktop'), (5083, 17, 1, 150.00, '2027-03-11', 'Desktop'), (5084, 25, 2, 360.00, '2026-12-28', 'Tablet'), (5085, 22, 2, 220.00, '2027-04-28', 'Desktop'), (5086, 14, 1, 80.00, '2027-05-12', 'Mobile'), (5087, 10, 1, 250.00, '2026-08-21', 'Smart TV'), (5088, 11, 2, 1200.00, '2027-03-31', 'Desktop'), (5089, 22, 2, 220.00, '2026-11-26', 'Smart TV'), (5090, 32, 1, 35.00, '2027-05-10', 'Mobile'), (5091, 31, 1, 500.00, '2026-10-12', 'Mobile'), (5092, 22, 1, 110.00, '2026-09-23', 'Smart TV'), (5093, 33, 1, 25.00, '2027-04-02', 'Desktop'), (5094, 29, 2, 800.00, '2027-02-04', 'Desktop'), (5095, 21, 1, 700.00, '2026-12-13', 'Tablet'), (5096, 14, 2, 160.00, '2026-12-13', 'Smart TV'), (5097, 33, 1, 25.00, '2026-09-25', 'Mobile'), (5098, 13, 1, 450.00, '2027-04-13', 'Mobile'), (5099, 26, 1, 950.00, '2026-10-31', 'Smart TV'), (5100, 13, 1, 450.00, '2027-01-22', 'Tablet'), (5101, 22, 1, 110.00, '2027-01-23', 'Mobile'), (5102, 10, 1, 250.00, '2026-10-18', 'Mobile'), (5103, 32, 1, 35.00, '2027-04-02', 'Desktop'), (5104, 18, 1, 900.00, '2026-12-09', 'Mobile'), (5105, 30, 1, 1100.00, '2027-04-29', 'Tablet'), (5106, 12, 1, 300.00, '2026-09-27', 'Mobile'), (5107, 31, 1, 500.00, '2027-04-18', 'Desktop'), (5108, 25, 1, 180.00, '2026-09-14', 'Desktop'), (5109, 13, 1, 450.00, '2027-02-25', 'Desktop'), (5110, 29, 1, 400.00, '2027-03-05', 'Tablet'), (5111, 10, 1, 250.00, '2027-03-22', 'Desktop'), (5112, 13, 1, 450.00, '2027-01-24', 'Mobile'), (5113, 22, 2, 220.00, '2027-01-26', 'Desktop'), (5114, 16, 1, 40.00, '2027-02-20', 'Desktop'), (5115, 14, 1, 80.00, '2026-08-10', 'Mobile'), (5116, 33, 3, 75.00, '2027-04-10', 'Tablet'), (5117, 31, 1, 500.00, '2027-03-28', 'Smart TV'), (5118, 30, 1, 1100.00, '2027-04-25', 'Mobile'), (5119, 17, 1, 150.00, '2027-05-02', 'Tablet'), (5120, 31, 2, 1000.00, '2026-11-02', 'Tablet'), (5121, 18, 3, 2700.00, '2026-10-02', 'Desktop'), (5122, 24, 1, 130.00, '2027-02-11', 'Mobile'), (5123, 32, 1, 35.00, '2027-04-11', 'Mobile'), (5124, 10, 1, 250.00, '2027-05-16', 'Mobile'), (5125, 22, 1, 110.00, '2026-11-06', 'Desktop'), (5126, 28, 1, 300.00, '2027-05-03', 'Smart TV'), (5127, 26, 2, 1900.00, '2026-08-25', 'Desktop'), (5128, 27, 2, 440.00, '2027-03-23', 'Desktop'), (5129, 19, 2, 1000.00, '2026-10-18', 'Desktop'), (5130, 32, 1, 35.00, '2027-02-15', 'Desktop'), (5131, 15, 1, 1200.00, '2026-10-20', 'Mobile'), (5132, 17, 1, 150.00, '2027-03-14', 'Smart TV'), (5133, 19, 2, 1000.00, '2027-01-26', 'Mobile'), (5134, 26, 2, 1900.00, '2027-01-09', 'Smart TV'), (5135, 30, 1, 1100.00, '2027-03-25', 'Desktop'), (5136, 16, 1, 40.00, '2027-01-03', 'Mobile'), (5137, 10, 2, 500.00, '2027-04-18', 'Mobile'), (5138, 17, 1, 150.00, '2026-10-19', 'Mobile'), (5139, 13, 2, 900.00, '2027-03-29', 'Mobile'), (5140, 23, 1, 80.00, '2027-04-14', 'Desktop'), (5141, 12, 1, 300.00, '2027-02-07', 'Smart TV'), (5142, 11, 1, 600.00, '2027-03-02', 'Desktop'), (5143, 29, 2, 800.00, '2026-11-11', 'Mobile'), (5144, 19, 1, 500.00, '2026-10-14', 'Desktop'), (5145, 15, 2, 2400.00, '2027-01-07', 'Tablet'), (5146, 24, 1, 130.00, '2027-05-21', 'Tablet'), (5147, 12, 1, 300.00, '2027-05-10', 'Mobile'), (5148, 21, 1, 700.00, '2027-04-07', 'Mobile'), (5149, 26, 1, 950.00, '2026-09-18', 'Mobile'), (5150, 16, 3, 120.00, '2027-01-31', 'Smart TV'), (5151, 13, 1, 450.00, '2026-09-17', 'Smart TV'), (5152, 11, 1, 600.00, '2027-05-13', 'Mobile'), (5153, 27, 3, 660.00, '2027-04-18', 'Smart TV'), (5154, 32, 1, 35.00, '2027-04-07', 'Smart TV'), (5155, 25, 3, 540.00, '2026-10-03', 'Desktop'), (5156, 27, 1, 220.00, '2026-10-28', 'Desktop'), (5157, 18, 3, 2700.00, '2026-12-27', 'Mobile'), (5158, 24, 1, 130.00, '2026-10-15', 'Desktop'), (5159, 23, 1, 80.00, '2026-11-26', 'Tablet'), (5160, 34, 1, 350.00, '2027-05-06', 'Mobile'), (5161, 27, 1, 220.00, '2027-01-07', 'Desktop'), (5162, 34, 1, 350.00, '2027-02-08', 'Mobile'), (5163, 14, 3, 240.00, '2026-11-01', 'Desktop'), (5164, 19, 2, 1000.00, '2027-04-20', 'Smart TV'), (5165, 14, 1, 80.00, '2026-10-14', 'Tablet'), (5166, 31, 1, 500.00, '2027-02-04', 'Mobile'), (5167, 24, 1, 130.00, '2027-04-08', 'Mobile'), (5168, 10, 1, 250.00, '2026-12-02', 'Smart TV'), (5169, 19, 1, 500.00, '2026-12-23', 'Mobile'), (5170, 16, 1, 40.00, '2027-05-06', 'Tablet'), (5171, 13, 2, 900.00, '2027-03-07', 'Mobile'), (5172, 29, 1, 400.00, '2027-03-04', 'Mobile'), (5173, 30, 1, 1100.00, '2027-02-08', 'Mobile'), (5174, 30, 1, 1100.00, '2026-11-17', 'Desktop'), (5175, 20, 1, 60.00, '2027-02-27', 'Desktop'), (5176, 11, 2, 1200.00, '2026-12-24', 'Desktop'), (5177, 13, 1, 450.00, '2027-01-19', 'Tablet'), (5178, 32, 2, 70.00, '2026-11-20', 'Mobile'), (5179, 27, 2, 440.00, '2027-01-04', 'Mobile'), (5180, 21, 1, 700.00, '2026-11-17', 'Desktop'), (5181, 32, 1, 35.00, '2027-04-04', 'Mobile'), (5182, 14, 1, 80.00, '2027-05-16', 'Desktop'), (5183, 11, 2, 1200.00, '2027-05-12', 'Mobile'), (5184, 10, 2, 500.00, '2027-01-26', 'Tablet'), (5185, 25, 1, 180.00, '2027-04-19', 'Smart TV'), (5186, 24, 2, 260.00, '2027-04-08', 'Desktop'), (5187, 21, 1, 700.00, '2027-03-28', 'Mobile'), (5188, 23, 1, 80.00, '2027-04-16', 'Mobile'), (5189, 24, 1, 130.00, '2027-01-24', 'Mobile'), (5190, 14, 1, 80.00, '2027-01-13', 'Desktop'), (5191, 14, 1, 80.00, '2026-12-30', 'Desktop'), (5192, 19, 1, 500.00, '2027-04-23', 'Desktop'), (5193, 14, 2, 160.00, '2027-03-03', 'Mobile'), (5194, 26, 1, 950.00, '2027-04-11', 'Mobile'), (5195, 24, 2, 260.00, '2027-02-10', 'Tablet'), (5196, 18, 1, 900.00, '2027-05-06', 'Mobile'), (5197, 19, 1, 500.00, '2027-01-26', 'Mobile'), (5198, 34, 1, 350.00, '2027-01-26', 'Tablet'), (5199, 23, 1, 80.00, '2027-04-18', 'Tablet'), (5200, 22, 1, 110.00, '2027-01-29', 'Mobile'), (5201, 16, 1, 40.00, '2027-04-23', 'Mobile'), (5202, 14, 1, 80.00, '2027-01-26', 'Desktop'), (5203, 30, 1, 1100.00, '2026-11-30', 'Mobile'), (5204, 14, 1, 80.00, '2026-12-20', 'Mobile'), (5205, 11, 1, 600.00, '2027-02-03', 'Desktop'), (5206, 24, 1, 130.00, '2026-12-21', 'Desktop'), (5207, 27, 1, 220.00, '2027-02-26', 'Mobile'), (5208, 24, 1, 130.00, '2027-04-13', 'Mobile'), (5209, 18, 1, 900.00, '2027-01-31', 'Smart TV'), (5210, 21, 1, 700.00, '2026-12-21', 'Desktop'), (5211, 31, 1, 500.00, '2026-12-22', 'Desktop'), (5212, 17, 1, 150.00, '2027-05-18', 'Tablet'), (5213, 24, 1, 130.00, '2027-01-28', 'Mobile'), (5214, 20, 1, 60.00, '2027-04-08', 'Smart TV'), (5215, 22, 1, 110.00, '2027-01-13', 'Desktop'), (5216, 30, 1, 1100.00, '2027-03-26', 'Smart TV'), (5217, 13, 2, 900.00, '2027-01-05', 'Mobile'), (5218, 21, 1, 700.00, '2027-05-28', 'Tablet'), (5219, 26, 1, 950.00, '2027-05-10', 'Desktop'), (5220, 33, 2, 50.00, '2027-04-09', 'Tablet'), (5221, 25, 2, 360.00, '2027-05-03', 'Mobile'), (5222, 24, 2, 260.00, '2027-03-25', 'Smart TV'), (5223, 17, 1, 150.00, '2027-04-21', 'Desktop'), (5224, 32, 1, 35.00, '2027-01-31', 'Mobile'), (5225, 23, 1, 80.00, '2027-02-13', 'Smart TV'), (5226, 31, 1, 500.00, '2027-05-29', 'Desktop'), (5227, 31, 1, 500.00, '2027-04-09', 'Tablet'), (5228, 22, 1, 110.00, '2027-01-19', 'Mobile'), (5229, 22, 2, 220.00, '2027-01-23', 'Mobile'), (5230, 33, 1, 25.00, '2027-04-20', 'Desktop'), (5231, 34, 1, 350.00, '2027-05-08', 'Desktop'), (5232, 16, 2, 80.00, '2027-03-20', 'Smart TV'), (5233, 10, 2, 500.00, '2027-05-13', 'Mobile'), (5234, 17, 1, 150.00, '2027-03-03', 'Desktop'), (5235, 23, 1, 80.00, '2027-03-20', 'Desktop'), (5236, 14, 3, 240.00, '2027-05-24', 'Mobile'), (5237, 15, 1, 1200.00, '2027-01-30', 'Tablet'), (5238, 12, 1, 300.00, '2027-01-24', 'Desktop'), (5239, 28, 2, 600.00, '2027-04-08', 'Mobile'), (5240, 14, 1, 80.00, '2027-05-26', 'Desktop'), (5241, 30, 3, 3300.00, '2027-03-10', 'Tablet'), (5242, 32, 2, 70.00, '2027-03-14', 'Desktop'), (5243, 29, 2, 800.00, '2027-05-07', 'Desktop'), (5244, 25, 1, 180.00, '2027-03-17', 'Desktop'), (5245, 25, 2, 360.00, '2027-05-27', 'Desktop'), (5246, 15, 1, 1200.00, '2027-01-11', 'Mobile'), (5247, 13, 1, 450.00, '2027-04-10', 'Mobile'), (5248, 33, 2, 50.00, '2027-01-10', 'Mobile'), (5249, 13, 1, 450.00, '2027-04-08', 'Mobile'), (5250, 32, 1, 35.00, '2027-05-04', 'Desktop'), (5251, 19, 1, 500.00, '2027-03-26', 'Desktop'), (5252, 24, 3, 390.00, '2027-02-25', 'Desktop'), (5253, 29, 1, 400.00, '2027-03-30', 'Mobile'), (5254, 21, 2, 1400.00, '2027-04-28', 'Mobile'), (5255, 29, 1, 400.00, '2026-06-05', 'Desktop'), (5256, 13, 1, 450.00, '2027-04-08', 'Tablet'), (5257, 30, 1, 1100.00, '2027-04-28', 'Tablet'), (5258, 16, 1, 40.00, '2027-05-24', 'Mobile'), (5259, 11, 1, 600.00, '2027-05-30', 'Mobile'), (5260, 20, 2, 120.00, '2027-02-17', 'Mobile'), (5261, 30, 2, 2200.00, '2027-03-01', 'Desktop'), (5262, 14, 1, 80.00, '2027-04-27', 'Desktop'), (5263, 15, 1, 1200.00, '2027-04-21', 'Mobile'), (5264, 16, 1, 40.00, '2027-04-18', 'Desktop'), (5265, 13, 1, 450.00, '2027-04-24', 'Mobile'), (5266, 22, 1, 110.00, '2027-02-05', 'Desktop'), (5267, 30, 1, 1100.00, '2027-04-20', 'Tablet'), (5268, 17, 2, 300.00, '2027-05-20', 'Desktop'), (5269, 14, 2, 160.00, '2027-02-22', 'Mobile'), (5270, 33, 1, 25.00, '2027-05-17', 'Mobile'), (5271, 17, 2, 300.00, '2027-03-14', 'Mobile'), (5272, 21, 1, 700.00, '2027-05-27', 'Tablet'), (5273, 22, 1, 110.00, '2027-05-31', 'Tablet'), (5274, 32, 2, 70.00, '2027-03-12', 'Desktop'), (5275, 30, 1, 1100.00, '2027-04-30', 'Desktop'), (5276, 29, 1, 400.00, '2027-05-26', 'Desktop'), (5277, 30, 1, 1100.00, '2027-02-16', 'Mobile'), (5278, 17, 1, 150.00, '2027-05-20', 'Mobile'), (5279, 20, 2, 120.00, '2027-02-26', 'Desktop'), (5280, 32, 1, 35.00, '2027-05-06', 'Smart TV'), (5281, 15, 1, 1200.00, '2027-05-13', 'Smart TV'), (5282, 10, 1, 250.00, '2027-03-19', 'Smart TV'), (5283, 10, 1, 250.00, '2027-05-11', 'Smart TV'), (5284, 11, 1, 600.00, '2027-05-12', 'Desktop'), (5285, 22, 1, 110.00, '2027-03-15', 'Desktop'), (5286, 10, 1, 250.00, '2027-04-04', 'Mobile'), (5287, 17, 1, 150.00, '2027-03-27', 'Mobile'), (5288, 17, 1, 150.00, '2027-05-25', 'Mobile'), (5289, 33, 1, 25.00, '2027-03-25', 'Desktop'), (5290, 24, 2, 260.00, '2027-05-03', 'Tablet'), (5291, 27, 1, 220.00, '2027-05-03', 'Mobile'), (5292, 26, 1, 950.00, '2027-05-30', 'Smart TV'), (5293, 28, 1, 300.00, '2027-04-21', 'Mobile'), (5294, 25, 1, 180.00, '2027-05-23', 'Mobile'), (5295, 18, 2, 1800.00, '2027-05-22', 'Mobile'), (5296, 19, 3, 1500.00, '2027-05-20', 'Tablet'), (5297, 23, 1, 80.00, '2027-03-27', 'Smart TV'), (5298, 26, 1, 950.00, '2027-05-30', 'Mobile'), (5299, 31, 1, 500.00, '2027-04-16', 'Mobile'), (5300, 10, 1, 250.00, '2027-04-22', 'Tablet'), (5301, 22, 1, 110.00, '2027-04-11', 'Desktop'), (5302, 14, 1, 80.00, '2027-03-16', 'Desktop'), (5303, 30, 3, 3300.00, '2027-05-18', 'Tablet'), (5304, 10, 1, 250.00, '2027-05-28', 'Mobile'), (5305, 10, 3, 750.00, '2027-04-16', 'Smart TV'), (5306, 28, 1, 300.00, '2027-04-01', 'Mobile'), (5307, 19, 1, 500.00, '2027-05-22', 'Desktop'), (5308, 25, 1, 180.00, '2027-04-05', 'Desktop'), (5309, 20, 1, 60.00, '2027-05-23', 'Smart TV'), (5310, 10, 2, 500.00, '2027-05-26', 'Mobile'), (5311, 12, 1, 300.00, '2027-05-31', 'Tablet'), (5312, 27, 1, 220.00, '2027-04-16', 'Smart TV'), (5313, 26, 2, 1900.00, '2027-05-02', 'Tablet'), (5314, 26, 1, 950.00, '2027-04-08', 'Tablet'), (5315, 32, 1, 35.00, '2027-04-23', 'Desktop'), (5316, 34, 1, 350.00, '2027-05-03', 'Mobile'), (5317, 18, 1, 900.00, '2027-04-23', 'Mobile'), (5318, 14, 1, 80.00, '2027-04-11', 'Mobile'), (5319, 26, 1, 950.00, '2027-04-22', 'Smart TV'), (5320, 10, 1, 250.00, '2027-04-10', 'Desktop'), (5321, 28, 1, 300.00, '2027-04-30', 'Desktop'), (5322, 25, 1, 180.00, '2027-05-26', 'Desktop'), (5323, 17, 1, 150.00, '2027-04-16', 'Mobile'), (5324, 23, 1, 80.00, '2027-04-17', 'Mobile'), (5325, 11, 1, 600.00, '2027-05-19', 'Desktop'), (5326, 24, 1, 130.00, '2027-05-24', 'Tablet'), (5327, 21, 1, 700.00, '2027-04-23', 'Smart TV'), (5328, 30, 1, 1100.00, '2027-05-31', 'Smart TV'), (5329, 25, 3, 540.00, '2027-05-10', 'Desktop'), (5330, 24, 1, 130.00, '2027-04-23', 'Smart TV'), (5331, 21, 2, 1400.00, '2027-04-26', 'Mobile'), (5332, 29, 1, 400.00, '2027-05-26', 'Desktop'), (5333, 12, 1, 300.00, '2027-05-20', 'Tablet'), (5334, 33, 1, 25.00, '2027-05-31', 'Mobile'), (5335, 17, 1, 150.00, '2027-05-29', 'Smart TV'), (5336, 20, 1, 60.00, '2027-04-30', 'Smart TV'), (5337, 21, 1, 700.00, '2027-05-19', 'Mobile'), (5338, 32, 1, 35.00, '2027-05-14', 'Smart TV'), (5339, 27, 2, 440.00, '2027-05-20', 'Desktop'), (5340, 13, 1, 450.00, '2027-05-14', 'Desktop'), (5341, 10, 3, 750.00, '2027-05-11', 'Mobile'), (5342, 34, 1, 350.00, '2027-05-21', 'Tablet'), (5343, 28, 2, 600.00, '2027-05-04', 'Mobile'), (5344, 16, 1, 40.00, '2027-05-10', 'Mobile'), (5345, 18, 1, 900.00, '2027-05-06', 'Smart TV'), (5346, 17, 1, 150.00, '2027-05-10', 'Mobile'), (5347, 13, 1, 450.00, '2027-05-28', 'Mobile'), (5348, 12, 1, 300.00, '2027-05-27', 'Tablet'), (5349, 17, 1, 150.00, '2027-05-25', 'Mobile'), (5350, 34, 1, 350.00, '2027-05-19', 'Desktop'), (5351, 18, 1, 900.00, '2027-05-30', 'Mobile'), (5352, 21, 1, 700.00, '2027-05-24', 'Mobile'), (5353, 14, 2, 160.00, '2027-05-25', 'Mobile'), (5354, 16, 2, 80.00, '2027-05-26', 'Desktop'), (5355, 13, 1, 450.00, '2027-05-26', 'Mobile'), (5356, 20, 1, 60.00, '2027-05-31', 'Desktop'), (5357, 13, 1, 450.00, '2027-05-23', 'Mobile'), (5358, 34, 3, 1050.00, '2027-05-27', 'Smart TV'), (5359, 20, 1, 60.00, '2027-05-29', 'Desktop'), (5360, 22, 1, 110.00, '2027-05-25', 'Mobile'), (5361, 34, 1, 350.00, '2027-05-31', 'Mobile'), (5362, 13, 1, 450.00, '2027-05-27', 'Mobile'), (5363, 11, 3, 1800.00, '2027-05-30', 'Mobile'), (5364, 14, 2, 160.00, '2027-05-31', 'Desktop'), (5365, 17, 1, 150.00, '2027-05-31', 'Desktop'), (5066, 16, 2, 80.00, '2026-06-05', 'Tablet'), (5067, 34, 1, 350.00, '2026-07-10', 'Smart TV'), (5068, 10, 1, 250.00, '2027-05-06', 'Desktop'), (5069, 26, 1, 950.00, '2026-09-14', 'Tablet'), (5070, 26, 1, 950.00, '2026-09-11', 'Desktop'), (5071, 29, 1, 400.00, '2026-12-12', 'Smart TV'), (5072, 34, 1, 350.00, '2026-12-02', 'Desktop'), (5073, 13, 1, 450.00, '2027-03-31', 'Desktop'), (5074, 12, 1, 300.00, '2026-10-19', 'Tablet'), (5075, 32, 1, 35.00, '2026-11-07', 'Mobile'), (5076, 27, 2, 440.00, '2027-04-13', 'Mobile'), (5077, 21, 1, 700.00, '2027-01-18', 'Mobile'), (5078, 18, 1, 900.00, '2026-06-17', 'Smart TV'), (5079, 33, 1, 25.00, '2027-01-29', 'Mobile'), (5080, 29, 1, 400.00, '2026-10-31', 'Mobile'), (5081, 10, 1, 250.00, '2027-02-06', 'Mobile'), (5082, 21, 1, 700.00, '2026-09-01', 'Mobile'), (5083, 27, 1, 220.00, '2026-09-18', 'Mobile'), (5084, 14, 1, 80.00, '2027-05-30', 'Mobile'), (5085, 19, 1, 500.00, '2027-03-09', 'Tablet'), (5086, 29, 1, 400.00, '2026-10-19', 'Desktop'), (5087, 12, 1, 300.00, '2026-08-29', 'Tablet'), (5088, 15, 1, 1200.00, '2027-04-01', 'Mobile'), (5089, 14, 1, 80.00, '2027-04-29', 'Mobile'), (5090, 33, 1, 25.00, '2027-03-17', 'Mobile'), (5091, 25, 1, 180.00, '2026-09-17', 'Desktop'), (5092, 17, 2, 300.00, '2027-04-10', 'Desktop'), (5093, 22, 1, 110.00, '2027-04-05', 'Desktop'), (5094, 21, 1, 700.00, '2026-12-05', 'Mobile'), (5095, 33, 1, 25.00, '2026-08-02', 'Smart TV'), (5096, 29, 1, 400.00, '2026-10-14', 'Mobile'), (5097, 12, 1, 300.00, '2026-09-16', 'Mobile'), (5098, 33, 2, 50.00, '2026-12-30', 'Tablet'), (5099, 31, 2, 1000.00, '2027-01-23', 'Mobile'), (5100, 14, 2, 160.00, '2026-07-23', 'Smart TV'), (5101, 20, 1, 60.00, '2027-04-16', 'Tablet'), (5102, 22, 1, 110.00, '2026-11-03', 'Tablet'), (5103, 28, 1, 300.00, '2027-01-03', 'Mobile'), (5104, 18, 2, 1800.00, '2026-09-15', 'Smart TV'), (5105, 26, 1, 950.00, '2027-03-10', 'Mobile'), (5106, 13, 1, 450.00, '2027-04-21', 'Desktop'), (5107, 13, 1, 450.00, '2027-03-13', 'Smart TV'), (5108, 15, 1, 1200.00, '2026-07-22', 'Tablet'), (5109, 13, 2, 900.00, '2026-10-22', 'Tablet'), (5110, 12, 1, 300.00, '2027-05-27', 'Mobile'), (5111, 23, 2, 160.00, '2026-08-22', 'Mobile'), (5112, 16, 1, 40.00, '2026-12-17', 'Desktop'), (5113, 21, 2, 1400.00, '2026-11-04', 'Smart TV'), (5114, 10, 2, 500.00, '2027-02-24', 'Tablet'), (5115, 33, 1, 25.00, '2026-12-13', 'Smart TV'), (5116, 17, 1, 150.00, '2026-10-22', 'Desktop'), (5117, 21, 1, 700.00, '2027-01-25', 'Desktop'), (5118, 31, 1, 500.00, '2027-04-07', 'Desktop'), (5119, 18, 1, 900.00, '2026-11-12', 'Tablet'), (5120, 19, 1, 500.00, '2027-03-28', 'Desktop'), (5121, 24, 1, 130.00, '2027-02-21', 'Desktop'), (5122, 24, 1, 130.00, '2026-11-10', 'Mobile'), (5123, 22, 1, 110.00, '2027-04-18', 'Mobile'), (5124, 28, 1, 300.00, '2026-09-17', 'Mobile'), (5125, 15, 1, 1200.00, '2026-10-08', 'Mobile'), (5126, 22, 2, 220.00, '2027-02-10', 'Mobile'), (5127, 17, 1, 150.00, '2027-05-26', 'Mobile'), (5128, 15, 1, 1200.00, '2026-10-17', 'Mobile'), (5129, 16, 1, 40.00, '2026-12-20', 'Mobile'), (5130, 19, 1, 500.00, '2026-10-04', 'Mobile'), (5131, 10, 1, 250.00, '2027-01-16', 'Mobile'), (5132, 27, 1, 220.00, '2027-02-16', 'Tablet'), (5133, 19, 2, 1000.00, '2027-03-27', 'Mobile'), (5134, 18, 2, 1800.00, '2026-12-19', 'Desktop'), (5135, 22, 1, 110.00, '2027-01-02', 'Desktop'), (5136, 19, 1, 500.00, '2027-03-24', 'Tablet'), (5137, 16, 1, 40.00, '2027-05-02', 'Mobile'), (5138, 13, 1, 450.00, '2027-05-13', 'Desktop'), (5139, 24, 1, 130.00, '2027-05-30', 'Desktop'), (5140, 24, 2, 260.00, '2027-04-26', 'Desktop'), (5141, 13, 1, 450.00, '2026-10-09', 'Desktop'), (5142, 12, 3, 900.00, '2026-12-16', 'Desktop'), (5143, 14, 1, 80.00, '2027-02-21', 'Desktop'), (5144, 16, 1, 40.00, '2027-02-22', 'Tablet'), (5145, 11, 1, 600.00, '2027-05-16', 'Mobile'), (5146, 32, 2, 70.00, '2027-01-20', 'Mobile'), (5147, 26, 1, 950.00, '2027-02-08', 'Desktop'), (5148, 27, 1, 220.00, '2026-10-09', 'Desktop'), (5149, 11, 1, 600.00, '2026-09-11', 'Mobile'), (5150, 21, 1, 700.00, '2026-10-05', 'Tablet'), (5151, 22, 1, 110.00, '2027-05-29', 'Desktop'), (5152, 19, 1, 500.00, '2027-03-22', 'Desktop'), (5153, 28, 2, 600.00, '2027-02-04', 'Mobile'), (5154, 30, 2, 2200.00, '2026-09-26', 'Desktop'), (5155, 21, 2, 1400.00, '2026-09-22', 'Mobile'), (5156, 17, 1, 150.00, '2027-05-04', 'Desktop'), (5157, 30, 2, 2200.00, '2026-09-20', 'Desktop'), (5158, 26, 1, 950.00, '2027-04-02', 'Mobile'), (5159, 15, 2, 2400.00, '2027-03-16', 'Tablet'), (5160, 10, 1, 250.00, '2026-12-25', 'Tablet'), (5161, 24, 1, 130.00, '2026-09-25', 'Smart TV'), (5162, 25, 1, 180.00, '2027-04-13', 'Mobile'), (5163, 29, 1, 400.00, '2026-10-01', 'Tablet'), (5164, 18, 1, 900.00, '2027-03-16', 'Tablet'), (5165, 14, 2, 160.00, '2027-02-12', 'Mobile')""")

    # cur.execute("""INSERT INTO purchases (user_id, product_id, quantity, total_price, purchase_date, device_category) VALUES (5146, 19, 1, 500.00, '2027-03-15', 'Desktop'), (5320, 21, 1, 700.00, '2027-05-10', 'Smart TV'), (5170, 28, 1, 300.00, '2026-11-14', 'Mobile'), (5093, 20, 1, 60.00, '2027-05-16', 'Desktop'), (5358, 13, 1, 450.00, '2027-05-25', 'Desktop'), (5327, 14, 1, 80.00, '2027-05-21', 'Smart TV'), (5162, 22, 2, 220.00, '2027-04-04', 'Desktop'), (5289, 32, 1, 35.00, '2027-05-14', 'Smart TV'), (5260, 10, 1, 250.00, '2027-04-14', 'Tablet'), (5361, 25, 1, 180.00, '2027-05-30', 'Mobile'), (5067, 30, 3, 3300.00, '2026-09-21', 'Mobile'), (5233, 24, 1, 130.00, '2026-12-27', 'Tablet'), (5315, 21, 1, 700.00, '2027-04-05', 'Mobile'), (5096, 31, 1, 500.00, '2026-10-21', 'Desktop'), (5322, 33, 1, 25.00, '2027-04-26', 'Mobile'), (5324, 28, 1, 300.00, '2027-04-16', 'Mobile'), (5206, 26, 1, 950.00, '2026-12-25', 'Mobile'), (5067, 13, 1, 450.00, '2026-07-06', 'Mobile'), (5197, 28, 1, 300.00, '2026-12-27', 'Mobile'), (5192, 14, 3, 240.00, '2026-12-31', 'Tablet'), (5249, 22, 1, 110.00, '2027-05-01', 'Smart TV'), (5075, 31, 1, 500.00, '2026-09-20', 'Smart TV'), (5163, 28, 2, 600.00, '2027-01-29', 'Mobile'), (5243, 33, 2, 50.00, '2027-02-27', 'Mobile'), (5363, 19, 1, 500.00, '2027-05-30', 'Smart TV'), (5102, 27, 1, 220.00, '2026-12-24', 'Mobile'), (5173, 13, 1, 450.00, '2026-11-05', 'Smart TV'), (5315, 21, 1, 700.00, '2027-04-23', 'Desktop'), (5125, 12, 1, 300.00, '2026-09-17', 'Desktop'), (5154, 23, 1, 80.00, '2027-03-19', 'Mobile'), (5244, 34, 1, 350.00, '2027-04-26', 'Desktop'), (5314, 10, 2, 500.00, '2027-04-29', 'Mobile'), (5351, 22, 2, 220.00, '2027-05-22', 'Desktop'), (5148, 31, 1, 500.00, '2026-10-28', 'Tablet'), (5104, 29, 1, 400.00, '2026-12-10', 'Mobile'), (5113, 30, 1, 1100.00, '2026-12-23', 'Desktop'), (5351, 19, 1, 500.00, '2027-05-17', 'Tablet'), (5106, 32, 1, 35.00, '2026-07-29', 'Desktop'), (5252, 19, 2, 1000.00, '2027-01-27', 'Desktop'), (5268, 32, 1, 35.00, '2027-05-06', 'Desktop'), (5096, 31, 1, 500.00, '2026-12-18', 'Desktop'), (5171, 12, 1, 300.00, '2026-10-28', 'Desktop'), (5134, 31, 2, 1000.00, '2026-10-07', 'Mobile'), (5188, 34, 1, 350.00, '2026-11-07', 'Mobile'), (5247, 10, 1, 250.00, '2027-01-14', 'Mobile'), (5073, 12, 1, 300.00, '2027-02-25', 'Desktop'), (5200, 16, 2, 80.00, '2027-03-22', 'Desktop'), (5315, 31, 1, 500.00, '2027-05-05', 'Smart TV'), (5110, 20, 2, 120.00, '2026-12-30', 'Tablet'), (5127, 14, 1, 80.00, '2026-09-07', 'Tablet'), (5259, 25, 1, 180.00, '2027-04-30', 'Desktop'), (5071, 29, 1, 400.00, '2026-10-04', 'Smart TV'), (5223, 33, 2, 50.00, '2026-12-09', 'Tablet'), (5142, 33, 1, 25.00, '2027-04-28', 'Mobile'), (5263, 10, 1, 250.00, '2027-02-23', 'Desktop'), (5284, 22, 1, 110.00, '2027-04-17', 'Mobile'), (5356, 27, 1, 220.00, '2027-05-25', 'Mobile'), (5209, 29, 1, 400.00, '2027-04-01', 'Mobile'), (5331, 31, 1, 500.00, '2027-05-30', 'Desktop'), (5268, 33, 1, 25.00, '2027-04-19', 'Desktop'), (5133, 24, 1, 130.00, '2027-05-02', 'Mobile'), (5347, 22, 1, 110.00, '2027-05-23', 'Desktop'), (5159, 27, 1, 220.00, '2027-02-17', 'Tablet'), (5232, 14, 2, 160.00, '2027-05-04', 'Mobile'), (5228, 14, 3, 240.00, '2027-04-20', 'Mobile'), (5251, 12, 1, 300.00, '2027-03-29', 'Mobile'), (5334, 27, 1, 220.00, '2027-04-29', 'Mobile'), (5118, 19, 2, 1000.00, '2027-01-16', 'Smart TV'), (5153, 28, 2, 600.00, '2027-01-08', 'Tablet'), (5136, 32, 2, 70.00, '2026-11-02', 'Tablet'), (5246, 28, 1, 300.00, '2027-02-18', 'Desktop'), (5331, 21, 3, 2100.00, '2027-05-24', 'Desktop'), (5243, 16, 1, 40.00, '2027-01-06', 'Mobile'), (5307, 19, 1, 500.00, '2027-03-30', 'Desktop'), (5254, 24, 1, 130.00, '2027-05-24', 'Mobile'), (5088, 29, 1, 400.00, '2027-02-18', 'Mobile'), (5237, 25, 1, 180.00, '2027-01-15', 'Desktop'), (5283, 31, 1, 500.00, '2027-05-31', 'Mobile'), (5136, 25, 2, 360.00, '2027-03-17', 'Mobile'), (5315, 29, 1, 400.00, '2027-04-21', 'Desktop'), (5347, 16, 1, 40.00, '2027-05-31', 'Tablet'), (5170, 31, 1, 500.00, '2027-03-20', 'Mobile'), (5288, 33, 1, 25.00, '2027-05-29', 'Mobile'), (5277, 14, 1, 80.00, '2027-02-25', 'Smart TV'), (5120, 32, 1, 35.00, '2026-10-01', 'Desktop'), (5128, 30, 1, 1100.00, '2027-02-21', 'Desktop'), (5184, 27, 1, 220.00, '2027-04-06', 'Desktop'), (5125, 19, 1, 500.00, '2026-10-12', 'Tablet'), (5257, 30, 1, 1100.00, '2027-02-20', 'Mobile'), (5099, 32, 1, 35.00, '2026-12-05', 'Desktop'), (5340, 34, 1, 350.00, '2027-05-26', 'Tablet'), (5316, 30, 1, 1100.00, '2027-05-15', 'Desktop'), (5283, 32, 1, 35.00, '2027-04-24', 'Desktop'), (5258, 34, 1, 350.00, '2027-03-15', 'Mobile'), (5183, 32, 1, 35.00, '2026-12-06', 'Mobile'), (5259, 25, 1, 180.00, '2027-02-21', 'Desktop'), (5067, 20, 1, 60.00, '2026-11-19', 'Mobile'), (5206, 15, 1, 1200.00, '2026-12-07', 'Smart TV'), (5205, 29, 3, 1200.00, '2027-01-18', 'Mobile'), (5100, 10, 2, 500.00, '2026-09-24', 'Mobile'), (5290, 16, 1, 40.00, '2027-04-24', 'Tablet'), (5131, 24, 1, 130.00, '2026-12-13', 'Mobile'), (5298, 10, 1, 250.00, '2027-05-10', 'Desktop'), (5177, 11, 2, 1200.00, '2027-03-05', 'Mobile'), (5250, 16, 2, 80.00, '2027-05-03', 'Mobile'), (5137, 32, 1, 35.00, '2026-12-25', 'Tablet'), (5286, 17, 1, 150.00, '2027-03-23', 'Tablet'), (5309, 22, 1, 110.00, '2027-04-13', 'Desktop'), (5214, 26, 1, 950.00, '2027-05-20', 'Mobile'), (5334, 13, 1, 450.00, '2027-05-01', 'Tablet'), (5315, 27, 1, 220.00, '2027-04-24', 'Tablet'), (5109, 18, 1, 900.00, '2027-04-26', 'Desktop'), (5082, 25, 1, 180.00, '2026-06-20', 'Smart TV'), (5145, 21, 1, 700.00, '2026-11-11', 'Mobile'), (5110, 11, 1, 600.00, '2026-08-10', 'Desktop'), (5344, 15, 1, 1200.00, '2027-05-30', 'Desktop'), (5155, 17, 2, 300.00, '2027-03-10', 'Tablet'), (5083, 22, 2, 220.00, '2027-03-12', 'Mobile'), (5191, 15, 1, 1200.00, '2027-02-02', 'Desktop'), (5213, 24, 1, 130.00, '2027-04-24', 'Mobile'), (5186, 24, 3, 390.00, '2027-04-05', 'Tablet'), (5132, 30, 1, 1100.00, '2027-04-18', 'Mobile'), (5073, 24, 1, 130.00, '2026-12-25', 'Tablet'), (5122, 26, 3, 2850.00, '2027-01-29', 'Tablet'), (5087, 19, 3, 1500.00, '2027-03-24', 'Mobile'), (5152, 29, 3, 1200.00, '2027-01-08', 'Tablet'), (5337, 22, 1, 110.00, '2027-05-29', 'Desktop'), (5170, 22, 1, 110.00, '2027-01-07', 'Mobile'), (5097, 21, 1, 700.00, '2026-10-30', 'Mobile'), (5260, 18, 1, 900.00, '2027-04-29', 'Smart TV'), (5113, 18, 1, 900.00, '2026-12-01', 'Mobile'), (5361, 19, 1, 500.00, '2027-05-30', 'Mobile'), (5324, 12, 1, 300.00, '2027-05-27', 'Tablet'), (5267, 25, 2, 360.00, '2027-04-11', 'Mobile'), (5077, 16, 1, 40.00, '2027-05-12', 'Smart TV'), (5187, 15, 1, 1200.00, '2027-05-29', 'Desktop'), (5101, 26, 1, 950.00, '2027-05-29', 'Mobile'), (5179, 19, 1, 500.00, '2026-11-13', 'Desktop'), (5135, 13, 1, 450.00, '2026-12-28', 'Desktop'), (5356, 10, 1, 250.00, '2027-05-28', 'Tablet'), (5099, 33, 1, 25.00, '2026-11-02', 'Desktop'), (5207, 27, 2, 440.00, '2026-12-03', 'Desktop'), (5258, 23, 1, 80.00, '2027-05-21', 'Smart TV'), (5135, 15, 1, 1200.00, '2026-10-28', 'Tablet'), (5205, 14, 2, 160.00, '2027-03-10', 'Desktop'), (5159, 11, 1, 600.00, '2027-01-06', 'Smart TV'), (5083, 17, 2, 300.00, '2027-02-05', 'Desktop'), (5134, 22, 1, 110.00, '2027-05-22', 'Smart TV'), (5231, 23, 1, 80.00, '2027-05-06', 'Smart TV'), (5076, 32, 1, 35.00, '2026-11-11', 'Mobile'), (5066, 32, 1, 35.00, '2027-04-06', 'Mobile'), (5341, 17, 2, 300.00, '2027-05-06', 'Smart TV'), (5093, 16, 2, 80.00, '2027-05-14', 'Mobile'), (5071, 22, 1, 110.00, '2026-10-26', 'Desktop'), (5282, 13, 1, 450.00, '2027-04-25', 'Tablet'), (5261, 18, 1, 900.00, '2027-04-23', 'Smart TV'), (5074, 34, 1, 350.00, '2026-09-08', 'Mobile'), (5153, 29, 2, 800.00, '2027-02-18', 'Desktop'), (5231, 14, 1, 80.00, '2027-03-03', 'Tablet'), (5216, 13, 1, 450.00, '2027-01-03', 'Mobile'), (5293, 29, 2, 800.00, '2027-04-20', 'Tablet'), (5285, 19, 1, 500.00, '2027-02-24', 'Smart TV'), (5090, 20, 1, 60.00, '2026-07-30', 'Smart TV'), (5106, 34, 1, 350.00, '2027-04-13', 'Mobile'), (5191, 14, 1, 80.00, '2026-12-24', 'Desktop'), (5355, 20, 1, 60.00, '2027-05-31', 'Desktop'), (5240, 18, 1, 900.00, '2027-04-11', 'Desktop'), (5358, 20, 1, 60.00, '2027-05-24', 'Desktop'), (5328, 32, 1, 35.00, '2027-05-09', 'Desktop'), (5172, 15, 1, 1200.00, '2026-11-30', 'Mobile'), (5205, 20, 1, 60.00, '2026-11-17', 'Tablet'), (5338, 30, 3, 3300.00, '2027-05-23', 'Desktop'), (5100, 33, 1, 25.00, '2026-10-18', 'Desktop'), (5189, 12, 1, 300.00, '2027-03-19', 'Smart TV'), (5185, 16, 1, 40.00, '2027-04-01', 'Mobile'), (5078, 28, 2, 600.00, '2026-09-26', 'Tablet'), (5137, 22, 2, 220.00, '2027-02-03', 'Mobile'), (5200, 25, 1, 180.00, '2027-03-29', 'Desktop'), (5075, 33, 1, 25.00, '2026-09-14', 'Desktop'), (5324, 10, 1, 250.00, '2027-04-21', 'Tablet'), (5193, 16, 1, 40.00, '2026-11-03', 'Mobile'), (5115, 14, 1, 80.00, '2027-01-16', 'Tablet'), (5251, 21, 1, 700.00, '2027-01-24', 'Mobile'), (5156, 29, 1, 400.00, '2026-12-12', 'Tablet'), (5259, 25, 1, 180.00, '2027-01-30', 'Desktop'), (5068, 22, 1, 110.00, '2027-02-25', 'Tablet'), (5184, 14, 1, 80.00, '2027-05-03', 'Mobile'), (5296, 31, 1, 500.00, '2027-03-20', 'Mobile'), (5076, 32, 1, 35.00, '2027-04-10', 'Mobile'), (5340, 30, 1, 1100.00, '2027-05-11', 'Mobile'), (5287, 18, 2, 1800.00, '2027-05-24', 'Mobile'), (5311, 24, 1, 130.00, '2027-03-29', 'Tablet'), (5291, 33, 1, 25.00, '2027-04-04', 'Smart TV'), (5347, 22, 3, 330.00, '2027-05-24', 'Mobile'), (5188, 20, 1, 60.00, '2027-03-13', 'Tablet'), (5113, 20, 2, 120.00, '2026-09-01', 'Desktop'), (5132, 20, 2, 120.00, '2027-04-21', 'Mobile'), (5251, 11, 2, 1200.00, '2027-03-18', 'Tablet'), (5070, 25, 1, 180.00, '2026-09-21', 'Desktop'), (5213, 34, 1, 350.00, '2027-03-12', 'Tablet'), (5280, 34, 1, 350.00, '2027-04-11', 'Tablet'), (5108, 25, 1, 180.00, '2027-01-25', 'Desktop'), (5358, 34, 1, 350.00, '2027-05-22', 'Desktop'), (5245, 14, 1, 80.00, '2027-04-02', 'Smart TV'), (5201, 17, 1, 150.00, '2027-01-05', 'Mobile'), (5195, 30, 1, 1100.00, '2027-01-19', 'Mobile'), (5127, 25, 2, 360.00, '2026-09-19', 'Mobile'), (5226, 32, 1, 35.00, '2027-01-14', 'Tablet'), (5137, 26, 2, 1900.00, '2027-05-21', 'Mobile'), (5283, 11, 1, 600.00, '2027-05-27', 'Smart TV'), (5105, 31, 1, 500.00, '2027-05-10', 'Mobile'), (5331, 28, 3, 900.00, '2027-04-30', 'Desktop'), (5344, 18, 1, 900.00, '2027-05-17', 'Mobile'), (5215, 16, 1, 40.00, '2027-01-16', 'Tablet'), (5344, 13, 1, 450.00, '2027-05-21', 'Tablet'), (5271, 15, 1, 1200.00, '2027-03-27', 'Desktop'), (5330, 15, 3, 3600.00, '2027-04-27', 'Mobile'), (5131, 33, 2, 50.00, '2026-12-30', 'Mobile'), (5339, 28, 1, 300.00, '2027-05-02', 'Mobile'), (5242, 34, 2, 700.00, '2027-01-15', 'Tablet'), (5198, 17, 2, 300.00, '2027-05-07', 'Desktop'), (5258, 17, 1, 150.00, '2027-03-31', 'Desktop'), (5188, 22, 2, 220.00, '2027-02-12', 'Mobile'), (5269, 18, 3, 2700.00, '2027-05-06', 'Mobile'), (5256, 11, 1, 600.00, '2027-03-01', 'Mobile'), (5092, 32, 1, 35.00, '2026-12-21', 'Mobile'), (5213, 29, 2, 800.00, '2027-01-21', 'Smart TV'), (5151, 18, 1, 900.00, '2027-01-19', 'Smart TV'), (5122, 26, 3, 2850.00, '2026-08-18', 'Desktop'), (5281, 11, 1, 600.00, '2027-03-31', 'Mobile'), (5294, 15, 1, 1200.00, '2027-05-07', 'Mobile'), (5211, 23, 1, 80.00, '2027-02-14', 'Mobile'), (5309, 11, 1, 600.00, '2027-04-01', 'Desktop'), (5295, 32, 3, 105.00, '2027-03-08', 'Smart TV'), (5365, 11, 1, 600.00, '2027-05-31', 'Mobile'), (5213, 16, 1, 40.00, '2027-01-19', 'Tablet'), (5096, 16, 1, 40.00, '2027-01-21', 'Mobile'), (5273, 30, 2, 2200.00, '2027-05-03', 'Mobile'), (5351, 25, 1, 180.00, '2027-05-27', 'Desktop'), (5329, 30, 1, 1100.00, '2027-05-28', 'Tablet'), (5354, 34, 3, 1050.00, '2027-05-31', 'Desktop'), (5234, 16, 3, 120.00, '2027-04-07', 'Mobile'), (5206, 30, 1, 1100.00, '2027-05-03', 'Mobile'), (5162, 11, 1, 600.00, '2027-02-25', 'Tablet'), (5176, 17, 3, 450.00, '2027-03-06', 'Smart TV'), (5120, 26, 1, 950.00, '2026-08-28', 'Desktop'), (5178, 28, 1, 300.00, '2027-05-03', 'Tablet'), (5335, 33, 1, 25.00, '2027-05-15', 'Mobile'), (5083, 20, 1, 60.00, '2026-10-12', 'Tablet'), (5306, 28, 1, 300.00, '2027-03-27', 'Smart TV'), (5266, 20, 2, 120.00, '2027-02-01', 'Mobile'), (5252, 24, 1, 130.00, '2027-02-14', 'Desktop'), (5250, 15, 1, 1200.00, '2027-05-25', 'Desktop'), (5092, 25, 1, 180.00, '2027-03-29', 'Desktop'), (5077, 18, 2, 1800.00, '2026-08-18', 'Desktop'), (5147, 27, 1, 220.00, '2026-12-21', 'Mobile'), (5241, 10, 1, 250.00, '2027-01-03', 'Mobile'), (5137, 30, 1, 1100.00, '2027-02-15', 'Desktop'), (5250, 21, 2, 1400.00, '2027-01-31', 'Tablet'), (5289, 11, 2, 1200.00, '2027-04-30', 'Tablet'), (5122, 11, 1, 600.00, '2026-08-18', 'Mobile'), (5184, 29, 1, 400.00, '2027-04-06', 'Desktop'), (5112, 22, 1, 110.00, '2027-01-24', 'Desktop'), (5353, 21, 2, 1400.00, '2027-05-17', 'Mobile'), (5115, 10, 1, 250.00, '2026-11-17', 'Desktop'), (5126, 15, 1, 1200.00, '2026-09-10', 'Mobile'), (5146, 27, 1, 220.00, '2027-01-27', 'Desktop'), (5287, 30, 1, 1100.00, '2027-04-20', 'Desktop'), (5349, 28, 1, 300.00, '2027-05-30', 'Mobile'), (5349, 28, 1, 300.00, '2027-05-17', 'Mobile'), (5082, 23, 1, 80.00, '2026-12-06', 'Mobile'), (5129, 20, 1, 60.00, '2026-10-01', 'Tablet'), (5191, 10, 2, 500.00, '2026-12-04', 'Mobile'), (5362, 11, 1, 600.00, '2027-05-27', 'Mobile'), (5353, 34, 1, 350.00, '2027-05-31', 'Tablet'), (5118, 29, 1, 400.00, '2026-10-16', 'Desktop'), (5326, 27, 1, 220.00, '2027-04-26', 'Mobile'), (5307, 16, 1, 40.00, '2027-05-21', 'Tablet'), (5277, 34, 2, 700.00, '2027-05-08', 'Mobile'), (5203, 34, 2, 700.00, '2027-05-17', 'Tablet'), (5326, 19, 1, 500.00, '2027-04-15', 'Desktop'), (5331, 27, 1, 220.00, '2027-05-27', 'Tablet'), (5183, 32, 2, 70.00, '2027-05-21', 'Tablet'), (5340, 14, 2, 160.00, '2027-05-11', 'Tablet'), (5246, 20, 1, 60.00, '2027-01-19', 'Smart TV'), (5090, 21, 1, 700.00, '2027-04-27', 'Desktop'), (5079, 17, 1, 150.00, '2027-05-27', 'Mobile'), (5175, 34, 1, 350.00, '2027-02-02', 'Mobile'), (5116, 20, 3, 180.00, '2026-08-30', 'Tablet'), (5076, 14, 1, 80.00, '2026-11-28', 'Desktop'), (5158, 26, 1, 950.00, '2027-03-12', 'Mobile'), (5259, 18, 1, 900.00, '2027-03-25', 'Mobile'), (5212, 34, 1, 350.00, '2027-04-29', 'Desktop'), (5211, 30, 1, 1100.00, '2027-03-29', 'Desktop'), (5160, 27, 1, 220.00, '2027-03-14', 'Smart TV'), (5324, 19, 1, 500.00, '2027-05-16', 'Desktop'), (5290, 19, 2, 1000.00, '2027-03-22', 'Desktop'), (5331, 29, 1, 400.00, '2027-05-19', 'Tablet'), (5107, 23, 1, 80.00, '2026-09-19', 'Mobile'), (5125, 16, 1, 40.00, '2027-04-28', 'Mobile'), (5303, 14, 1, 80.00, '2027-04-06', 'Desktop'), (5279, 32, 1, 35.00, '2027-05-12', 'Tablet'), (5219, 23, 2, 160.00, '2027-02-04', 'Desktop'), (5360, 22, 1, 110.00, '2027-05-31', 'Desktop'), (5097, 10, 1, 250.00, '2027-04-10', 'Mobile'), (5309, 22, 1, 110.00, '2027-05-10', 'Smart TV'), (5287, 26, 1, 950.00, '2027-04-14', 'Mobile'), (5164, 22, 1, 110.00, '2026-12-08', 'Mobile'), (5288, 21, 1, 700.00, '2027-05-03', 'Desktop'), (5148, 25, 1, 180.00, '2027-02-17', 'Tablet'), (5306, 20, 1, 60.00, '2027-05-08', 'Tablet'), (5213, 12, 1, 300.00, '2027-02-27', 'Desktop'), (5145, 14, 1, 80.00, '2026-10-13', 'Mobile'), (5085, 11, 3, 1800.00, '2026-11-23', 'Tablet'), (5135, 26, 1, 950.00, '2026-09-20', 'Desktop'), (5304, 10, 1, 250.00, '2027-04-20', 'Desktop'), (5147, 12, 1, 300.00, '2027-03-22', 'Mobile'), (5154, 14, 1, 80.00, '2027-03-07', 'Mobile'), (5134, 14, 3, 240.00, '2026-09-10', 'Desktop'), (5267, 26, 1, 950.00, '2027-03-05', 'Mobile'), (5204, 33, 1, 25.00, '2027-05-27', 'Mobile'), (5101, 18, 1, 900.00, '2026-12-06', 'Smart TV'), (5092, 23, 1, 80.00, '2027-05-24', 'Desktop'), (5070, 10, 1, 250.00, '2027-05-19', 'Desktop'), (5217, 15, 1, 1200.00, '2027-05-18', 'Mobile'), (5325, 14, 3, 240.00, '2027-04-27', 'Mobile'), (5341, 33, 1, 25.00, '2027-05-25', 'Desktop'), (5342, 20, 1, 60.00, '2027-05-06', 'Mobile'), (5264, 25, 1, 180.00, '2027-02-04', 'Desktop'), (5159, 20, 2, 120.00, '2026-10-01', 'Mobile'), (5143, 32, 1, 35.00, '2026-10-29', 'Desktop'), (5221, 32, 2, 70.00, '2027-03-06', 'Desktop'), (5110, 32, 1, 35.00, '2026-08-19', 'Mobile'), (5361, 21, 1, 700.00, '2027-05-31', 'Mobile'), (5307, 29, 2, 800.00, '2027-04-19', 'Desktop'), (5327, 10, 1, 250.00, '2027-04-30', 'Mobile'), (5338, 34, 1, 350.00, '2027-05-14', 'Mobile'), (5167, 28, 1, 300.00, '2027-04-24', 'Mobile'), (5150, 15, 1, 1200.00, '2026-09-19', 'Desktop'), (5092, 34, 1, 350.00, '2026-11-11', 'Desktop'), (5346, 24, 1, 130.00, '2027-05-23', 'Mobile'), (5182, 31, 3, 1500.00, '2026-12-18', 'Mobile'), (5158, 10, 2, 500.00, '2026-11-12', 'Mobile'), (5135, 11, 1, 600.00, '2027-01-23', 'Desktop'), (5094, 22, 1, 110.00, '2027-02-26', 'Tablet'), (5250, 31, 1, 500.00, '2027-04-01', 'Tablet'), (5262, 30, 2, 2200.00, '2027-05-21', 'Tablet'), (5240, 15, 1, 1200.00, '2027-04-03', 'Smart TV'), (5169, 31, 1, 500.00, '2027-03-22', 'Desktop'), (5111, 20, 1, 60.00, '2027-04-29', 'Tablet'), (5095, 18, 1, 900.00, '2026-12-02', 'Mobile'), (5152, 25, 1, 180.00, '2027-01-12', 'Desktop'), (5265, 30, 1, 1100.00, '2027-05-09', 'Tablet'), (5071, 19, 1, 500.00, '2026-08-29', 'Desktop'), (5245, 15, 2, 2400.00, '2027-01-14', 'Desktop'), (5361, 14, 3, 240.00, '2027-05-29', 'Smart TV'), (5075, 20, 3, 180.00, '2027-05-08', 'Mobile'), (5095, 20, 1, 60.00, '2026-10-05', 'Mobile'), (5270, 17, 1, 150.00, '2027-04-20', 'Mobile'), (5320, 19, 1, 500.00, '2027-05-13', 'Smart TV'), (5246, 33, 1, 25.00, '2027-04-15', 'Mobile'), (5083, 24, 1, 130.00, '2027-03-09', 'Tablet'), (5342, 31, 1, 500.00, '2027-05-27', 'Smart TV'), (5297, 23, 1, 80.00, '2027-03-30', 'Mobile'), (5348, 14, 2, 160.00, '2027-05-13', 'Mobile'), (5205, 14, 2, 160.00, '2027-05-25', 'Smart TV'), (5312, 18, 1, 900.00, '2027-05-14', 'Mobile'), (5167, 11, 1, 600.00, '2027-05-08', 'Mobile'), (5205, 10, 1, 250.00, '2027-05-08', 'Mobile'), (5284, 29, 3, 1200.00, '2027-04-09', 'Desktop'), (5093, 28, 1, 300.00, '2026-08-19', 'Desktop'), (5126, 22, 3, 330.00, '2026-11-29', 'Desktop'), (5348, 27, 1, 220.00, '2027-05-10', 'Tablet'), (5281, 16, 1, 40.00, '2027-04-26', 'Desktop'), (5247, 16, 1, 40.00, '2027-04-19', 'Mobile'), (5208, 23, 2, 160.00, '2027-04-24', 'Mobile'), (5314, 34, 1, 350.00, '2027-05-19', 'Mobile'), (5072, 18, 1, 900.00, '2026-09-10', 'Desktop'), (5147, 23, 1, 80.00, '2027-04-07', 'Desktop'), (5143, 31, 2, 1000.00, '2027-04-24', 'Mobile'), (5351, 16, 1, 40.00, '2027-05-28', 'Mobile'), (5256, 10, 1, 250.00, '2027-05-28', 'Mobile'), (5213, 11, 1, 600.00, '2026-12-16', 'Desktop'), (5171, 27, 1, 220.00, '2026-11-23', 'Desktop'), (5203, 20, 1, 60.00, '2027-03-23', 'Tablet'), (5271, 24, 1, 130.00, '2027-03-20', 'Mobile'), (5351, 13, 1, 450.00, '2027-05-27', 'Mobile'), (5270, 28, 2, 600.00, '2027-04-27', 'Smart TV'), (5361, 15, 1, 1200.00, '2027-05-29', 'Tablet'), (5298, 13, 2, 900.00, '2027-05-09', 'Mobile'), (5262, 17, 1, 150.00, '2027-03-06', 'Tablet'), (5271, 26, 1, 950.00, '2027-05-24', 'Mobile'), (5250, 25, 1, 180.00, '2027-01-11', 'Mobile'), (5084, 26, 1, 950.00, '2026-09-02', 'Mobile'), (5208, 19, 1, 500.00, '2026-12-07', 'Mobile'), (5168, 10, 1, 250.00, '2027-01-13', 'Desktop'), (5336, 19, 1, 500.00, '2027-05-11', 'Mobile'), (5098, 34, 1, 350.00, '2027-05-30', 'Mobile'), (5216, 18, 1, 900.00, '2026-12-07', 'Desktop'), (5284, 31, 1, 500.00, '2027-02-26', 'Mobile')""")

    # cur.execute('INSERT INTO user_activity (user_id, login_date, device_category) VALUES (5066, "2026-06-01", "Mobile"), (5066, "2026-06-21", "Mobile"), (5067, "2026-06-02", "Mobile"), (5068, "2026-06-03", "Desktop"), (5069, "2026-06-04", "Mobile"), (5070, "2026-06-06", "Desktop"), (5071, "2026-06-06", "Smart TV"), (5072, "2026-06-08", "Tablet"), (5073, "2026-06-09", "Mobile"), (5074, "2026-06-10", "Mobile"), (5075, "2026-06-11", "Tablet"), (5076, "2026-06-13", "Mobile"), (5077, "2026-06-14", "Mobile"), (5077, "2026-12-25", "Mobile"), (5078, "2026-06-15", "Desktop"), (5079, "2026-06-16", "Mobile"), (5080, "2026-06-18", "Smart TV"), (5080, "2026-09-17", "Mobile"), (5080, "2026-10-16", "Desktop"), (5081, "2026-06-19", "Desktop"), (5082, "2026-06-19", "Tablet"), (5082, "2027-05-22", "Mobile"), (5083, "2026-06-21", "Desktop"), (5083, "2026-06-27", "Desktop"), (5084, "2026-06-21", "Mobile"), (5085, "2026-06-23", "Desktop"), (5086, "2026-06-26", "Desktop"), (5086, "2026-07-29", "Desktop"), (5087, "2026-06-27", "Mobile"), (5088, "2026-06-27", "Smart TV"), (5089, "2026-06-30", "Desktop"), (5090, "2026-06-30", "Mobile"), (5091, "2026-07-02", "Smart TV"), (5091, "2026-07-26", "Mobile"), (5092, "2026-07-03", "Mobile"), (5093, "2026-07-03", "Mobile"), (5093, "2026-09-18", "Desktop"), (5094, "2026-07-05", "Desktop"), (5094, "2026-07-06", "Mobile"), (5095, "2026-07-07", "Desktop"), (5096, "2026-07-08", "Tablet"), (5097, "2026-07-09", "Desktop"), (5097, "2027-03-31", "Smart TV"), (5098, "2026-07-10", "Mobile"), (5098, "2027-02-12", "Smart TV"), (5098, "2027-04-07", "Mobile"), (5099, "2026-07-11", "Tablet"), (5100, "2026-07-11", "Mobile"), (5101, "2026-07-14", "Mobile"), (5102, "2026-07-15", "Tablet"), (5103, "2026-07-16", "Desktop"), (5104, "2026-07-18", "Tablet"), (5104, "2026-12-01", "Tablet"), (5105, "2026-07-18", "Tablet"), (5105, "2026-10-20", "Mobile"), (5106, "2026-07-18", "Tablet"), (5107, "2026-07-22", "Smart TV"), (5107, "2026-12-01", "Tablet"), (5107, "2027-05-19", "Mobile"), (5108, "2026-07-22", "Mobile"), (5108, "2026-07-23", "Mobile"), (5109, "2026-07-22", "Desktop"), (5110, "2026-07-24", "Mobile"), (5111, "2026-07-24", "Tablet"), (5112, "2026-07-27", "Desktop"), (5113, "2026-07-27", "Mobile"), (5114, "2026-07-28", "Mobile"), (5114, "2026-11-09", "Mobile"), (5115, "2026-07-30", "Tablet"), (5115, "2026-09-12", "Tablet"), (5116, "2026-07-31", "Smart TV"), (5116, "2026-08-06", "Tablet"), (5116, "2027-01-18", "Mobile"), (5117, "2026-08-02", "Desktop"), (5117, "2026-08-18", "Tablet"), (5117, "2026-09-24", "Mobile"), (5118, "2026-08-03", "Mobile"), (5118, "2026-08-19", "Tablet"), (5119, "2026-08-04", "Desktop"), (5120, "2026-08-04", "Mobile"), (5120, "2026-09-24", "Desktop"), (5121, "2026-08-07", "Desktop"), (5122, "2026-08-07", "Mobile"), (5123, "2026-08-09", "Mobile"), (5124, "2026-08-10", "Desktop"), (5125, "2026-08-11", "Mobile"), (5126, "2026-08-13", "Desktop"), (5127, "2026-08-14", "Mobile"), (5127, "2027-01-29", "Mobile"), (5128, "2026-08-15", "Mobile"), (5129, "2026-08-17", "Mobile"), (5129, "2026-09-12", "Desktop"), (5130, "2026-08-17", "Smart TV"), (5131, "2026-08-19", "Tablet"), (5131, "2026-08-20", "Tablet"), (5132, "2026-08-20", "Smart TV"), (5132, "2027-01-14", "Mobile"), (5133, "2026-08-21", "Mobile"), (5133, "2026-08-24", "Mobile"), (5133, "2026-09-27", "Mobile"), (5134, "2026-08-23", "Smart TV"), (5135, "2026-08-24", "Desktop"), (5136, "2026-08-25", "Mobile"), (5136, "2026-10-27", "Mobile"), (5137, "2026-08-26", "Mobile"), (5138, "2026-08-27", "Mobile"), (5139, "2026-08-30", "Tablet"), (5139, "2026-09-20", "Tablet"), (5139, "2026-10-13", "Desktop"), (5140, "2026-08-30", "Smart TV"), (5141, "2026-08-30", "Mobile"), (5141, "2026-08-31", "Smart TV"), (5141, "2027-01-09", "Mobile"), (5142, "2026-08-31", "Tablet"), (5142, "2026-10-21", "Smart TV"), (5143, "2026-09-01", "Mobile"), (5144, "2026-09-04", "Mobile"), (5145, "2026-09-05", "Mobile"), (5146, "2026-09-06", "Mobile"), (5147, "2026-09-07", "Desktop"), (5148, "2026-09-09", "Mobile"), (5148, "2026-12-10", "Smart TV"), (5149, "2026-09-09", "Mobile"), (5150, "2026-09-11", "Mobile"), (5151, "2026-09-12", "Mobile"), (5152, "2026-09-14", "Tablet"), (5153, "2026-09-15", "Mobile"), (5154, "2026-09-15", "Tablet"), (5155, "2026-09-17", "Tablet"), (5156, "2026-09-18", "Tablet"), (5157, "2026-09-19", "Mobile"), (5158, "2026-09-20", "Mobile"), (5159, "2026-09-22", "Desktop"), (5159, "2027-01-04", "Tablet"), (5159, "2027-04-05", "Mobile"), (5160, "2026-09-23", "Mobile"), (5161, "2026-09-24", "Desktop"), (5161, "2026-10-04", "Mobile"), (5162, "2026-09-26", "Mobile"), (5163, "2026-09-27", "Tablet"), (5164, "2026-09-29", "Mobile"), (5165, "2026-09-29", "Desktop"), (5166, "2026-10-01", "Desktop"), (5166, "2027-03-04", "Mobile"), (5167, "2026-10-02", "Mobile"), (5167, "2026-10-09", "Mobile"), (5167, "2026-12-17", "Mobile"), (5168, "2026-10-03", "Mobile"), (5169, "2026-10-03", "Desktop"), (5170, "2026-10-05", "Mobile"), (5171, "2026-10-07", "Desktop"), (5172, "2026-10-08", "Desktop"), (5173, "2026-10-10", "Mobile"), (5173, "2027-02-18", "Mobile"), (5174, "2026-10-10", "Mobile"), (5175, "2026-10-11", "Mobile"), (5176, "2026-10-13", "Desktop"), (5176, "2027-05-31", "Smart TV"), (5177, "2026-10-13", "Mobile"), (5177, "2026-12-12", "Mobile"), (5178, "2026-10-15", "Desktop"), (5179, "2026-10-17", "Mobile"), (5180, "2026-10-18", "Desktop"), (5181, "2026-10-19", "Mobile"), (5182, "2026-10-20", "Mobile"), (5183, "2026-10-21", "Mobile"), (5184, "2026-10-23", "Desktop"), (5185, "2026-10-24", "Mobile"), (5186, "2026-10-24", "Smart TV"), (5187, "2026-10-26", "Tablet"), (5187, "2026-11-07", "Mobile"), (5187, "2027-02-22", "Desktop"), (5188, "2026-10-26", "Desktop"), (5189, "2026-10-29", "Mobile"), (5190, "2026-10-30", "Tablet"), (5191, "2026-10-31", "Desktop"), (5192, "2026-11-02", "Tablet"), (5193, "2026-11-03", "Mobile"), (5194, "2026-11-03", "Desktop"), (5195, "2026-11-05", "Desktop"), (5195, "2026-11-08", "Mobile"), (5196, "2026-11-06", "Desktop"), (5196, "2026-11-07", "Smart TV"), (5197, "2026-11-07", "Mobile"), (5198, "2026-11-09", "Mobile"), (5199, "2026-11-10", "Desktop"), (5200, "2026-11-12", "Mobile"), (5200, "2027-04-03", "Mobile"), (5201, "2026-11-12", "Desktop"), (5202, "2026-11-13", "Desktop"), (5202, "2027-04-14", "Desktop"), (5203, "2026-11-14", "Mobile"), (5204, "2026-11-17", "Mobile"), (5205, "2026-11-17", "Tablet"), (5205, "2027-01-28", "Tablet"), (5206, "2026-11-18", "Mobile"), (5207, "2026-11-19", "Mobile"), (5208, "2026-11-20", "Desktop"), (5209, "2026-11-23", "Tablet"), (5209, "2026-12-22", "Tablet"), (5210, "2026-11-23", "Mobile"), (5211, "2026-11-24", "Mobile"), (5211, "2027-01-12", "Smart TV"), (5212, "2026-11-27", "Smart TV"), (5212, "2026-12-06", "Smart TV"), (5212, "2027-01-21", "Desktop"), (5213, "2026-11-27", "Desktop"), (5214, "2026-11-28", "Tablet"), (5215, "2026-11-29", "Mobile"), (5216, "2026-11-30", "Mobile"), (5216, "2027-03-27", "Mobile"), (5217, "2026-12-02", "Desktop"), (5218, "2026-12-02", "Tablet"), (5218, "2026-12-18", "Tablet"), (5218, "2027-02-23", "Tablet"), (5219, "2026-12-04", "Tablet"), (5220, "2026-12-04", "Desktop"), (5221, "2026-12-07", "Mobile"), (5222, "2026-12-08", "Mobile"), (5222, "2026-12-19", "Mobile"), (5223, "2026-12-09", "Tablet"), (5224, "2026-12-10", "Tablet"), (5225, "2026-12-12", "Mobile"), (5226, "2026-12-13", "Mobile"), (5226, "2027-01-21", "Smart TV"), (5227, "2026-12-14", "Smart TV"), (5228, "2026-12-15", "Desktop"), (5229, "2026-12-16", "Mobile"), (5230, "2026-12-19", "Mobile"), (5231, "2026-12-19", "Desktop"), (5231, "2027-02-01", "Mobile"), (5232, "2026-12-20", "Desktop"), (5232, "2026-12-24", "Mobile"), (5233, "2026-12-21", "Desktop"), (5233, "2027-02-21", "Mobile"), (5234, "2026-12-22", "Tablet"), (5235, "2026-12-24", "Desktop"), (5235, "2027-02-25", "Desktop"), (5236, "2026-12-26", "Desktop"), (5237, "2026-12-26", "Desktop"), (5238, "2026-12-26", "Mobile"), (5239, "2026-12-29", "Desktop"), (5240, "2026-12-29", "Desktop"), (5241, "2026-12-31", "Desktop"), (5241, "2027-01-04", "Mobile"), (5241, "2027-05-25", "Desktop"), (5242, "2027-01-01", "Tablet"), (5242, "2027-01-05", "Mobile"), (5243, "2027-01-01", "Tablet"), (5243, "2027-01-06", "Mobile"), (5244, "2027-01-04", "Tablet"), (5244, "2027-01-20", "Desktop"), (5245, "2027-01-06", "Tablet"), (5246, "2027-01-07", "Tablet"), (5246, "2027-01-08", "Mobile"), (5247, "2027-01-08", "Tablet"), (5248, "2027-01-08", "Smart TV"), (5248, "2027-01-10", "Tablet"), (5249, "2027-01-09", "Desktop"), (5250, "2027-01-10", "Mobile"), (5250, "2027-01-16", "Tablet"), (5251, "2027-01-12", "Desktop"), (5252, "2027-01-13", "Mobile"), (5252, "2027-02-02", "Mobile"), (5253, "2027-01-15", "Desktop"), (5253, "2027-02-03", "Mobile"), (5254, "2027-01-17", "Desktop"), (5254, "2027-03-30", "Smart TV"), (5255, "2026-01-17", "Tablet"), (5256, "2027-01-19", "Desktop"), (5257, "2027-01-20", "Smart TV"), (5258, "2027-01-20", "Smart TV"), (5258, "2027-01-22", "Tablet"), (5259, "2027-01-21", "Smart TV"), (5260, "2027-01-24", "Mobile"), (5261, "2027-01-24", "Smart TV"), (5261, "2027-04-12", "Desktop"), (5262, "2027-01-26", "Desktop"), (5263, "2027-01-27", "Mobile"), (5263, "2027-05-04", "Mobile"), (5264, "2027-01-28", "Mobile"), (5264, "2027-03-09", "Tablet"), (5265, "2027-01-29", "Desktop"), (5266, "2027-01-30", "Desktop"), (5267, "2027-02-01", "Tablet"), (5268, "2027-02-02", "Mobile"), (5269, "2027-02-03", "Mobile"), (5270, "2027-02-03", "Desktop"), (5271, "2027-02-06", "Mobile"), (5272, "2027-02-07", "Desktop"), (5273, "2027-02-08", "Mobile"), (5274, "2027-02-10", "Desktop"), (5275, "2027-02-10", "Mobile"), (5276, "2027-02-11", "Desktop"), (5277, "2027-02-13", "Mobile"), (5278, "2027-02-15", "Desktop"), (5279, "2027-02-15", "Tablet"), (5280, "2027-02-16", "Tablet"), (5280, "2027-05-10", "Mobile"), (5281, "2027-02-18", "Mobile"), (5282, "2027-02-19", "Tablet"), (5283, "2027-02-20", "Mobile"), (5284, "2027-02-21", "Mobile"), (5285, "2027-02-24", "Mobile"), (5286, "2027-02-24", "Mobile"), (5287, "2027-02-25", "Mobile"), (5288, "2027-02-26", "Mobile"), (5289, "2027-02-27", "Mobile"), (5289, "2027-04-14", "Mobile"), (5290, "2027-03-01", "Tablet"), (5291, "2027-03-01", "Desktop"), (5292, "2027-03-03", "Mobile"), (5293, "2027-03-04", "Tablet"), (5294, "2027-03-06", "Tablet"), (5294, "2027-03-15", "Desktop"), (5295, "2027-03-07", "Mobile"), (5296, "2027-03-08", "Mobile"), (5297, "2027-03-08", "Mobile"), (5298, "2027-03-11", "Tablet"), (5299, "2027-03-12", "Mobile"), (5299, "2027-03-18", "Desktop"), (5299, "2027-03-21", "Mobile"), (5300, "2027-03-13", "Tablet"), (5301, "2027-03-14", "Desktop"), (5302, "2027-03-15", "Mobile"), (5303, "2027-03-17", "Mobile"), (5304, "2027-03-19", "Desktop"), (5304, "2027-03-27", "Mobile"), (5305, "2027-03-20", "Mobile"), (5306, "2027-03-20", "Mobile"), (5307, "2027-03-21", "Tablet"), (5307, "2027-04-30", "Desktop"), (5308, "2027-03-24", "Mobile"), (5309, "2027-03-25", "Mobile"), (5310, "2027-03-25", "Desktop"), (5311, "2027-03-25", "Mobile"), (5312, "2027-03-28", "Smart TV"), (5312, "2027-04-03", "Desktop"), (5313, "2027-03-28", "Mobile"), (5314, "2027-03-30", "Mobile"), (5315, "2027-04-01", "Mobile"), (5316, "2027-04-03", "Desktop"), (5317, "2027-04-03", "Mobile"), (5318, "2027-04-03", "Mobile"), (5319, "2027-04-06", "Tablet"), (5320, "2027-04-06", "Mobile"), (5321, "2027-04-08", "Desktop"), (5322, "2027-04-08", "Smart TV"), (5323, "2027-04-09", "Desktop"), (5324, "2027-04-11", "Mobile"), (5325, "2027-04-13", "Tablet"), (5326, "2027-04-13", "Tablet"), (5327, "2027-04-15", "Desktop"), (5328, "2027-04-16", "Mobile"), (5328, "2027-04-21", "Desktop"), (5329, "2027-04-17", "Smart TV"), (5330, "2027-04-19", "Mobile"), (5331, "2027-04-20", "Mobile"), (5332, "2027-04-20", "Desktop"), (5332, "2027-04-21", "Tablet"), (5333, "2027-04-21", "Mobile"), (5334, "2027-04-22", "Tablet"), (5335, "2027-04-26", "Mobile"), (5336, "2027-04-26", "Tablet"), (5336, "2027-05-10", "Mobile"), (5337, "2027-04-27", "Smart TV"), (5338, "2027-04-28", "Mobile"), (5339, "2027-04-30", "Smart TV"), (5339, "2027-05-16", "Mobile"), (5340, "2027-05-01", "Desktop"), (5341, "2027-05-01", "Mobile"), (5342, "2027-05-04", "Mobile"), (5343, "2027-05-04", "Tablet"), (5344, "2027-05-06", "Mobile"), (5344, "2027-05-07", "Desktop"), (5344, "2027-05-15", "Desktop"), (5345, "2027-05-06", "Tablet"), (5346, "2027-05-08", "Desktop"), (5347, "2027-05-09", "Mobile"), (5348, "2027-05-10", "Smart TV"), (5348, "2027-05-11", "Mobile"), (5349, "2027-05-12", "Desktop"), (5350, "2027-05-13", "Desktop"), (5351, "2027-05-14", "Mobile"), (5352, "2027-05-15", "Mobile"), (5353, "2027-05-16", "Desktop"), (5354, "2027-05-17", "Desktop"), (5355, "2027-05-18", "Mobile"), (5356, "2027-05-21", "Mobile"), (5357, "2027-05-22", "Smart TV"), (5358, "2027-05-22", "Tablet"), (5358, "2027-05-23", "Desktop"), (5359, "2027-05-24", "Mobile"), (5360, "2027-05-24", "Mobile"), (5361, "2027-05-27", "Mobile"), (5362, "2027-05-27", "Mobile"), (5363, "2027-05-29", "Mobile"), (5364, "2027-05-30", "Mobile"), (5365, "2027-05-31", "Mobile"), (5365, "2027-06-01", "Tablet")')

    # cur.execute('INSERT INTO user_activity (user_id, login_date, device_category) VALUES (5066, "2026-06-01", "Desktop"), (5066, "2027-01-01", "Desktop"), (5067, "2026-06-01", "Tablet"), (5068, "2026-06-03", "Desktop"), (5068, "2027-05-17", "Smart TV"), (5069, "2026-06-04", "Desktop"), (5070, "2026-06-05", "Mobile"), (5070, "2027-03-03", "Desktop"), (5071, "2026-06-07", "Desktop"), (5071, "2026-06-07", "Mobile"), (5072, "2026-06-07", "Desktop"), (5073, "2026-06-08", "Desktop"), (5074, "2026-06-10", "Desktop"), (5074, "2026-06-10", "Tablet"), (5075, "2026-06-11", "Desktop"), (5077, "2026-06-13", "Desktop"), (5077, "2027-01-15", "Desktop"), (5078, "2026-06-15", "Mobile"), (5079, "2026-06-16", "Mobile"), (5080, "2026-06-17", "Desktop"), (5080, "2027-03-26", "Tablet"), (5081, "2026-06-19", "Tablet"), (5083, "2026-06-21", "Mobile"), (5084, "2026-06-23", "Mobile"), (5085, "2026-06-24", "Desktop"), (5086, "2026-06-24", "Smart TV"), (5086, "2027-01-10", "Smart TV"), (5087, "2026-06-26", "Tablet"), (5088, "2026-06-28", "Mobile"), (5089, "2026-06-29", "Mobile"), (5089, "2026-07-28", "Mobile"), (5091, "2026-07-01", "Desktop"), (5092, "2026-07-02", "Smart TV"), (5093, "2026-07-03", "Mobile"), (5093, "2026-07-12", "Desktop"), (5094, "2026-07-04", "Desktop"), (5094, "2026-07-10", "Tablet"), (5094, "2026-08-15", "Mobile"), (5095, "2026-07-05", "Tablet"), (5096, "2026-07-07", "Tablet"), (5096, "2026-07-21", "Smart TV"), (5096, "2027-03-12", "Desktop"), (5097, "2026-07-08", "Tablet"), (5098, "2026-07-10", "Mobile"), (5098, "2026-07-22", "Mobile"), (5099, "2026-07-11", "Mobile"), (5100, "2026-07-12", "Desktop"), (5101, "2026-07-12", "Mobile"), (5102, "2026-07-15", "Mobile"), (5103, "2026-07-15", "Desktop"), (5103, "2027-04-19", "Mobile"), (5104, "2026-07-17", "Smart TV"), (5105, "2026-12-02", "Smart TV"), (5106, "2026-07-19", "Mobile"), (5107, "2026-07-21", "Smart TV"), (5107, "2026-07-25", "Tablet"), (5107, "2026-10-11", "Mobile"), (5108, "2026-07-22", "Mobile"), (5109, "2026-07-22", "Desktop"), (5109, "2026-07-22", "Mobile"), (5109, "2026-08-05", "Mobile"), (5110, "2026-07-23", "Desktop"), (5111, "2026-07-25", "Desktop"), (5111, "2026-07-25", "Mobile"), (5112, "2026-07-27", "Desktop"), (5113, "2026-07-27", "Desktop"), (5115, "2026-07-29", "Smart TV"), (5116, "2026-08-02", "Mobile"), (5117, "2026-08-02", "Desktop"), (5118, "2026-08-04", "Mobile"), (5119, "2026-08-04", "Desktop"), (5120, "2026-08-05", "Mobile"), (5121, "2026-08-07", "Desktop"), (5121, "2026-08-13", "Desktop"), (5122, "2026-08-08", "Mobile"), (5122, "2026-08-28", "Desktop"), (5123, "2026-08-09", "Mobile"), (5124, "2026-08-10", "Smart TV"), (5125, "2026-08-10", "Desktop"), (5125, "2026-08-10", "Mobile"), (5127, "2026-08-14", "Desktop"), (5127, "2027-04-08", "Mobile"), (5128, "2026-08-15", "Desktop"), (5128, "2026-11-13", "Mobile"), (5129, "2026-08-17", "Desktop"), (5129, "2027-01-19", "Mobile"), (5130, "2026-08-19", "Mobile"), (5130, "2027-01-07", "Tablet"), (5131, "2026-08-19", "Tablet"), (5132, "2026-08-20", "Desktop"), (5133, "2026-08-21", "Mobile"), (5133, "2026-12-01", "Mobile"), (5134, "2026-08-21", "Mobile"), (5135, "2026-08-24", "Desktop"), (5137, "2026-08-26", "Tablet"), (5138, "2026-08-28", "Mobile"), (5139, "2026-08-29", "Desktop"), (5140, "2026-08-29", "Mobile"), (5140, "2026-11-29", "Mobile"), (5141, "2026-08-31", "Desktop"), (5141, "2026-11-16", "Mobile"), (5142, "2026-09-01", "Smart TV"), (5142, "2026-12-01", "Mobile"), (5142, "2027-03-28", "Tablet"), (5143, "2026-09-02", "Mobile"), (5144, "2026-09-05", "Desktop"), (5144, "2026-09-05", "Mobile"), (5145, "2026-09-06", "Desktop"), (5146, "2026-09-07", "Tablet"), (5147, "2026-09-07", "Tablet"), (5148, "2026-09-09", "Desktop"), (5149, "2026-09-10", "Desktop"), (5151, "2026-09-12", "Smart TV"), (5151, "2026-12-25", "Mobile"), (5152, "2026-09-14", "Smart TV"), (5152, "2026-09-14", "Tablet"), (5153, "2026-09-16", "Mobile"), (5154, "2026-09-16", "Desktop"), (5154, "2026-11-24", "Mobile"), (5155, "2026-09-17", "Desktop"), (5156, "2026-09-18", "Mobile"), (5157, "2026-09-20", "Desktop"), (5158, "2026-09-21", "Mobile"), (5160, "2026-09-22", "Mobile"), (5161, "2026-12-17", "Mobile"), (5162, "2026-09-29", "Mobile"), (5162, "2027-01-23", "Desktop"), (5163, "2026-09-27", "Desktop"), (5165, "2026-09-30", "Tablet"), (5165, "2026-10-04", "Tablet"), (5166, "2026-10-02", "Mobile"), (5166, "2026-12-18", "Smart TV"), (5167, "2026-10-03", "Desktop"), (5168, "2026-10-03", "Mobile"), (5169, "2026-10-03", "Desktop"), (5169, "2026-10-03", "Smart TV"), (5170, "2026-10-04", "Mobile"), (5171, "2026-10-07", "Desktop"), (5171, "2026-10-07", "Mobile"), (5171, "2026-10-25", "Desktop"), (5171, "2027-04-16", "Desktop"), (5172, "2026-10-08", "Mobile"), (5173, "2026-10-08", "Desktop"), (5174, "2026-10-10", "Desktop"), (5174, "2026-10-10", "Mobile"), (5175, "2026-10-12", "Mobile"), (5175, "2026-12-07", "Smart TV"), (5176, "2026-10-13", "Mobile"), (5177, "2026-10-14", "Mobile"), (5179, "2026-10-16", "Desktop"), (5179, "2027-03-22", "Tablet"), (5180, "2026-10-18", "Desktop"), (5181, "2027-01-28", "Tablet"), (5183, "2026-10-21", "Mobile"), (5184, "2026-10-22", "Mobile"), (5184, "2026-10-22", "Smart TV"), (5184, "2026-12-13", "Desktop"), (5185, "2026-10-24", "Desktop"), (5185, "2026-10-24", "Mobile"), (5185, "2026-11-03", "Mobile"), (5186, "2026-10-25", "Desktop"), (5187, "2026-10-25", "Desktop"), (5188, "2026-10-27", "Mobile"), (5188, "2026-10-30", "Smart TV"), (5189, "2026-10-29", "Desktop"), (5189, "2026-10-31", "Mobile"), (5190, "2026-10-30", "Desktop"), (5190, "2026-12-31", "Desktop"), (5191, "2026-10-30", "Desktop"), (5192, "2026-11-01", "Desktop"), (5193, "2026-11-02", "Desktop"), (5194, "2026-11-04", "Mobile"), (5195, "2026-11-04", "Mobile"), (5196, "2026-11-06", "Mobile"), (5197, "2026-11-06", "Tablet"), (5198, "2026-11-08", "Mobile"), (5199, "2026-11-10", "Tablet"), (5199, "2026-11-14", "Mobile"), (5199, "2026-12-05", "Desktop"), (5200, "2026-11-11", "Desktop"), (5201, "2026-11-12", "Smart TV"), (5202, "2026-11-13", "Desktop"), (5202, "2026-11-13", "Mobile"), (5203, "2026-11-16", "Mobile"), (5204, "2026-11-16", "Desktop"), (5204, "2026-11-16", "Mobile"), (5205, "2026-11-17", "Tablet"), (5205, "2026-11-30", "Desktop"), (5205, "2027-03-28", "Mobile"), (5205, "2027-05-14", "Desktop"), (5206, "2026-11-19", "Desktop"), (5207, "2026-11-20", "Mobile"), (5207, "2026-12-21", "Mobile"), (5208, "2026-11-21", "Mobile"), (5209, "2026-11-22", "Desktop"), (5209, "2026-12-10", "Mobile"), (5209, "2027-01-30", "Mobile"), (5210, "2026-11-24", "Mobile"), (5211, "2026-11-24", "Tablet"), (5212, "2026-11-28", "Desktop"), (5213, "2026-11-27", "Desktop"), (5213, "2026-11-27", "Smart TV"), (5214, "2026-11-28", "Mobile"), (5214, "2026-12-02", "Tablet"), (5215, "2026-11-29", "Mobile"), (5215, "2026-12-25", "Desktop"), (5216, "2026-12-01", "Mobile"), (5217, "2026-12-01", "Desktop"), (5218, "2026-12-03", "Desktop"), (5221, "2026-12-07", "Mobile"), (5222, "2026-12-07", "Mobile"), (5223, "2026-12-08", "Mobile"), (5224, "2026-12-09", "Mobile"), (5224, "2026-12-22", "Tablet"), (5224, "2026-12-25", "Mobile"), (5225, "2026-12-11", "Desktop"), (5225, "2026-12-11", "Mobile"), (5225, "2026-12-23", "Mobile"), (5226, "2026-12-12", "Smart TV"), (5226, "2027-02-04", "Desktop"), (5228, "2026-12-15", "Desktop"), (5228, "2027-01-09", "Mobile"), (5229, "2026-12-15", "Mobile"), (5230, "2026-12-18", "Tablet"), (5230, "2027-03-24", "Tablet"), (5231, "2026-12-19", "Desktop"), (5232, "2026-12-21", "Mobile"), (5233, "2026-12-21", "Mobile"), (5233, "2026-12-21", "Smart TV"), (5234, "2026-12-22", "Mobile"), (5235, "2026-12-25", "Mobile"), (5235, "2027-02-06", "Desktop"), (5236, "2026-12-25", "Desktop"), (5237, "2026-12-27", "Desktop"), (5238, "2026-12-28", "Desktop"), (5239, "2026-12-29", "Tablet"), (5239, "2026-12-31", "Smart TV"), (5239, "2027-01-11", "Mobile"), (5239, "2027-03-13", "Mobile"), (5241, "2026-12-30", "Smart TV"), (5243, "2027-01-02", "Mobile"), (5243, "2027-04-14", "Desktop"), (5244, "2027-01-05", "Mobile"), (5245, "2027-01-06", "Desktop"), (5245, "2027-03-02", "Tablet"), (5247, "2027-01-07", "Tablet"), (5248, "2027-01-08", "Mobile"), (5249, "2027-01-09", "Smart TV"), (5250, "2027-01-12", "Mobile"), (5251, "2027-01-12", "Mobile"), (5252, "2027-01-12", "Mobile"), (5253, "2027-01-15", "Tablet"), (5253, "2027-01-23", "Mobile"), (5254, "2027-01-16", "Mobile"), (5255, "2027-01-17", "Mobile"), (5256, "2027-01-19", "Tablet"), (5257, "2027-01-20", "Mobile"), (5258, "2027-01-22", "Mobile"), (5259, "2027-01-22", "Smart TV"), (5259, "2027-01-30", "Desktop"), (5260, "2027-01-23", "Desktop"), (5261, "2027-01-25", "Desktop"), (5261, "2027-03-02", "Mobile"), (5262, "2027-01-26", "Smart TV"), (5262, "2027-01-26", "Tablet"), (5263, "2027-01-26", "Mobile"), (5264, "2027-01-28", "Mobile"), (5265, "2027-01-29", "Desktop"), (5266, "2027-01-30", "Desktop"), (5267, "2027-01-31", "Mobile"), (5268, "2027-02-01", "Mobile"), (5268, "2027-02-02", "Mobile"), (5269, "2027-02-03", "Mobile"), (5269, "2027-06-01", "Mobile"), (5270, "2027-02-04", "Tablet"), (5271, "2027-02-07", "Desktop"), (5271, "2027-02-11", "Tablet"), (5272, "2027-02-08", "Tablet"), (5273, "2027-02-09", "Smart TV"), (5273, "2027-02-24", "Smart TV"), (5273, "2027-05-10", "Mobile"), (5274, "2027-02-09", "Desktop"), (5274, "2027-03-08", "Smart TV"), (5275, "2027-02-11", "Mobile"), (5276, "2027-02-11", "Mobile"), (5277, "2027-02-13", "Desktop"), (5278, "2027-02-14", "Desktop"), (5278, "2027-02-16", "Desktop"), (5278, "2027-04-08", "Mobile"), (5279, "2027-02-15", "Mobile"), (5279, "2027-05-27", "Tablet"), (5280, "2027-02-18", "Desktop"), (5281, "2027-02-18", "Mobile"), (5281, "2027-02-19", "Mobile"), (5282, "2027-02-20", "Mobile"), (5283, "2027-02-20", "Mobile"), (5283, "2027-05-20", "Tablet"), (5284, "2027-02-22", "Mobile"), (5285, "2027-02-24", "Mobile"), (5286, "2027-02-24", "Mobile"), (5287, "2027-02-25", "Mobile"), (5288, "2027-02-26", "Mobile"), (5288, "2027-02-27", "Tablet"), (5289, "2027-02-28", "Desktop"), (5289, "2027-03-01", "Desktop"), (5289, "2027-05-09", "Desktop"), (5291, "2027-03-01", "Mobile"), (5292, "2027-03-03", "Desktop"), (5292, "2027-03-11", "Mobile"), (5292, "2027-03-15", "Mobile"), (5294, "2027-03-05", "Desktop"), (5295, "2027-03-08", "Desktop"), (5296, "2027-03-08", "Desktop"), (5297, "2027-03-08", "Tablet"), (5298, "2027-03-10", "Tablet"), (5299, "2027-03-12", "Mobile"), (5299, "2027-03-13", "Desktop"), (5300, "2027-03-12", "Mobile"), (5301, "2027-03-13", "Desktop"), (5302, "2027-03-15", "Desktop"), (5304, "2027-03-18", "Mobile"), (5305, "2027-03-19", "Tablet"), (5305, "2027-04-04", "Mobile"), (5306, "2027-03-19", "Mobile"), (5307, "2027-03-21", "Desktop"), (5307, "2027-03-21", "Mobile"), (5308, "2027-03-24", "Mobile"), (5309, "2027-03-24", "Desktop"), (5310, "2027-03-25", "Smart TV"), (5311, "2027-03-26", "Desktop"), (5312, "2027-03-28", "Mobile"), (5313, "2027-03-29", "Desktop"), (5314, "2027-03-30", "Desktop"), (5315, "2027-04-01", "Mobile"), (5316, "2027-04-02", "Mobile"), (5317, "2027-04-03", "Mobile"), (5317, "2027-05-09", "Smart TV"), (5318, "2027-04-05", "Mobile"), (5319, "2027-04-05", "Mobile"), (5320, "2027-04-05", "Mobile"), (5322, "2027-04-09", "Mobile"), (5322, "2027-04-11", "Desktop"), (5323, "2027-04-10", "Mobile"), (5323, "2027-04-10", "Smart TV"), (5324, "2027-04-10", "Mobile"), (5325, "2027-04-12", "Mobile"), (5327, "2027-04-15", "Smart TV"), (5327, "2027-04-16", "Smart TV"), (5328, "2027-04-16", "Desktop"), (5329, "2027-04-16", "Desktop"), (5331, "2027-04-20", "Mobile"), (5331, "2027-04-20", "Tablet"), (5332, "2027-04-21", "Desktop"), (5333, "2027-04-22", "Desktop"), (5333, "2027-04-22", "Smart TV"), (5334, "2027-04-24", "Desktop"), (5335, "2027-04-25", "Mobile"), (5335, "2027-05-15", "Tablet"), (5336, "2027-04-25", "Smart TV"), (5337, "2027-04-27", "Desktop"), (5337, "2027-04-27", "Mobile"), (5338, "2027-04-27", "Mobile"), (5339, "2027-04-30", "Mobile"), (5340, "2027-05-01", "Smart TV"), (5341, "2027-05-01", "Mobile"), (5341, "2027-05-19", "Mobile"), (5342, "2027-05-02", "Desktop"), (5342, "2027-05-14", "Mobile"), (5343, "2027-05-04", "Mobile"), (5344, "2027-05-06", "Desktop"), (5345, "2027-05-07", "Mobile"), (5345, "2027-05-08", "Mobile"), (5346, "2027-05-08", "Mobile"), (5347, "2027-05-09", "Tablet"), (5347, "2027-05-10", "Tablet"), (5348, "2027-05-11", "Mobile"), (5348, "2027-05-15", "Desktop"), (5348, "2027-05-15", "Mobile"), (5349, "2027-05-12", "Mobile"), (5350, "2027-05-14", "Smart TV"), (5351, "2027-05-14", "Mobile"), (5352, "2027-05-14", "Smart TV"), (5353, "2027-05-16", "Mobile"), (5353, "2027-05-17", "Mobile"), (5353, "2027-05-22", "Tablet"), (5354, "2027-05-19", "Desktop"), (5356, "2027-05-19", "Mobile"), (5357, "2027-05-21", "Mobile"), (5358, "2027-05-23", "Desktop"), (5359, "2027-05-24", "Mobile"), (5359, "2027-05-24", "Tablet"), (5360, "2027-05-25", "Smart TV"), (5361, "2027-05-26", "Mobile"), (5361, "2027-05-26", "Tablet"), (5361, "2027-05-27", "Desktop"), (5362, "2027-05-29", "Desktop"), (5363, "2027-05-29", "Desktop"), (5363, "2027-05-30", "Tablet"), (5364, "2027-05-30", "Mobile"), (5365, "2027-05-30", "Mobile")')

    # cur.execute('INSERT INTO user_activity (user_id, login_date, device_category) VALUES (5067, "2026-07-24", "Desktop"), (5067, "2026-09-24", "Desktop"), (5068, "2027-01-14", "Desktop"), (5068, "2027-02-09", "Tablet"), (5068, "2027-03-30", "Tablet"), (5069, "2026-09-19", "Smart TV"), (5069, "2026-10-10", "Mobile"), (5069, "2026-12-24", "Desktop"), (5070, "2027-03-07", "Mobile"), (5071, "2026-06-18", "Mobile"), (5071, "2026-11-11", "Mobile"), (5071, "2027-03-28", "Desktop"), (5072, "2027-02-13", "Desktop"), (5072, "2027-04-10", "Desktop"), (5073, "2026-06-21", "Mobile"), (5073, "2027-03-30", "Desktop"), (5073, "2027-03-30", "Tablet"), (5075, "2026-10-05", "Mobile"), (5075, "2027-02-11", "Desktop"), (5076, "2026-10-20", "Desktop"), (5076, "2027-01-05", "Desktop"), (5076, "2027-03-20", "Mobile"), (5076, "2027-03-27", "Tablet"), (5076, "2027-05-22", "Mobile"), (5076, "2027-05-22", "Tablet"), (5077, "2026-09-24", "Desktop"), (5077, "2026-10-25", "Desktop"), (5077, "2026-12-15", "Desktop"), (5077, "2027-02-19", "Mobile"), (5077, "2027-02-19", "Tablet"), (5078, "2026-10-24", "Mobile"), (5078, "2027-01-31", "Desktop"), (5078, "2027-03-04", "Desktop"), (5079, "2026-09-22", "Smart TV"), (5079, "2027-01-11", "Desktop"), (5079, "2027-01-11", "Mobile"), (5080, "2026-08-18", "Tablet"), (5080, "2026-09-27", "Desktop"), (5080, "2026-10-22", "Mobile"), (5081, "2026-08-26", "Desktop"), (5081, "2027-02-24", "Tablet"), (5081, "2027-03-24", "Mobile"), (5082, "2026-11-22", "Desktop"), (5082, "2027-01-04", "Mobile"), (5082, "2027-01-15", "Tablet"), (5082, "2027-03-05", "Mobile"), (5082, "2027-03-05", "Tablet"), (5082, "2027-04-15", "Desktop"), (5082, "2027-04-15", "Mobile"), (5083, "2026-08-22", "Desktop"), (5083, "2027-03-02", "Mobile"), (5084, "2026-12-12", "Desktop"), (5084, "2027-02-12", "Mobile"), (5084, "2027-02-12", "Smart TV"), (5086, "2026-09-29", "Tablet"), (5086, "2027-02-11", "Desktop"), (5086, "2027-02-27", "Desktop"), (5086, "2027-05-19", "Mobile"), (5087, "2027-01-28", "Mobile"), (5087, "2027-03-24", "Mobile"), (5088, "2026-11-20", "Mobile"), (5088, "2027-01-24", "Mobile"), (5089, "2026-07-02", "Tablet"), (5089, "2026-08-17", "Mobile"), (5089, "2026-10-17", "Tablet"), (5089, "2026-10-26", "Smart TV"), (5090, "2027-04-13", "Tablet"), (5091, "2026-11-21", "Desktop"), (5091, "2027-04-11", "Desktop"), (5091, "2027-04-17", "Tablet"), (5093, "2026-08-02", "Desktop"), (5094, "2026-11-23", "Mobile"), (5094, "2026-12-12", "Mobile"), (5094, "2027-03-21", "Mobile"), (5095, "2026-07-13", "Desktop"), (5095, "2026-07-13", "Mobile"), (5095, "2026-08-04", "Smart TV"), (5095, "2026-11-14", "Tablet"), (5095, "2027-02-03", "Desktop"), (5096, "2026-10-26", "Desktop"), (5096, "2026-12-16", "Mobile"), (5096, "2027-03-01", "Smart TV"), (5096, "2027-05-08", "Mobile"), (5096, "2027-05-15", "Mobile"), (5097, "2026-09-08", "Mobile"), (5097, "2026-11-29", "Mobile"), (5097, "2026-12-03", "Mobile"), (5097, "2026-12-24", "Mobile"), (5097, "2026-12-24", "Smart TV"), (5100, "2026-07-26", "Mobile"), (5100, "2026-12-13", "Mobile"), (5100, "2027-02-14", "Mobile"), (5102, "2027-02-01", "Tablet"), (5102, "2027-04-16", "Mobile"), (5102, "2027-04-23", "Mobile"), (5103, "2027-06-01", "Tablet"), (5104, "2026-11-29", "Tablet"), (5104, "2027-01-07", "Desktop"), (5104, "2027-04-06", "Desktop"), (5104, "2027-04-06", "Smart TV"), (5105, "2026-10-02", "Mobile"), (5105, "2027-01-17", "Mobile"), (5105, "2027-02-06", "Mobile"), (5106, "2027-03-18", "Mobile"), (5106, "2027-05-12", "Desktop"), (5108, "2026-08-10", "Desktop"), (5108, "2026-09-03", "Desktop"), (5108, "2026-10-18", "Smart TV"), (5108, "2027-02-16", "Tablet"), (5108, "2027-04-15", "Mobile"), (5110, "2026-10-11", "Mobile"), (5110, "2027-04-13", "Mobile"), (5111, "2026-10-30", "Mobile"), (5111, "2027-05-24", "Mobile"), (5112, "2026-07-31", "Desktop"), (5113, "2026-10-23", "Mobile"), (5113, "2027-04-29", "Mobile"), (5116, "2026-08-02", "Mobile"), (5116, "2026-09-02", "Desktop"), (5116, "2027-02-08", "Smart TV"), (5117, "2026-09-07", "Mobile"), (5117, "2026-12-13", "Mobile"), (5117, "2027-01-02", "Tablet"), (5117, "2027-02-12", "Mobile"), (5118, "2026-09-16", "Tablet"), (5119, "2026-10-28", "Mobile"), (5119, "2027-01-16", "Desktop"), (5119, "2027-03-12", "Mobile"), (5120, "2026-11-25", "Desktop"), (5120, "2027-01-30", "Mobile"), (5120, "2027-01-31", "Desktop"), (5120, "2027-03-02", "Mobile"), (5122, "2026-10-20", "Smart TV"), (5122, "2026-12-19", "Mobile"), (5122, "2026-12-22", "Mobile"), (5122, "2027-05-13", "Mobile"), (5123, "2026-09-25", "Tablet"), (5123, "2027-01-27", "Desktop"), (5123, "2027-04-18", "Mobile"), (5124, "2026-11-06", "Desktop"), (5124, "2026-11-06", "Mobile"), (5124, "2027-03-02", "Desktop"), (5125, "2027-01-31", "Desktop"), (5125, "2027-01-31", "Tablet"), (5125, "2027-04-11", "Smart TV"), (5125, "2027-04-15", "Tablet"), (5126, "2026-09-22", "Mobile"), (5126, "2027-02-18", "Smart TV"), (5127, "2026-09-26", "Desktop"), (5127, "2026-11-09", "Desktop"), (5127, "2026-11-27", "Mobile"), (5127, "2027-01-19", "Mobile"), (5127, "2027-04-08", "Smart TV"), (5128, "2027-01-24", "Mobile"), (5128, "2027-02-05", "Tablet"), (5128, "2027-02-06", "Desktop"), (5128, "2027-02-06", "Mobile"), (5128, "2027-02-08", "Mobile"), (5129, "2027-01-03", "Desktop"), (5130, "2026-09-20", "Tablet"), (5130, "2027-03-16", "Desktop"), (5130, "2027-05-05", "Desktop"), (5130, "2027-05-05", "Mobile"), (5131, "2026-09-28", "Tablet"), (5131, "2026-11-20", "Mobile"), (5132, "2026-10-13", "Mobile"), (5132, "2026-10-13", "Tablet"), (5132, "2026-12-07", "Mobile"), (5132, "2027-03-04", "Tablet"), (5132, "2027-05-13", "Mobile"), (5133, "2027-02-22", "Desktop"), (5133, "2027-03-08", "Mobile"), (5133, "2027-05-19", "Tablet"), (5133, "2027-05-23", "Desktop"), (5134, "2026-10-31", "Desktop"), (5134, "2026-11-20", "Mobile"), (5134, "2027-01-11", "Mobile"), (5134, "2027-01-21", "Mobile"), (5135, "2026-09-08", "Desktop"), (5135, "2027-05-31", "Mobile"), (5136, "2026-11-07", "Mobile"), (5136, "2027-02-07", "Desktop"), (5136, "2027-02-07", "Mobile"), (5137, "2026-09-08", "Tablet"), (5137, "2026-11-16", "Desktop"), (5137, "2026-11-16", "Mobile"), (5137, "2027-01-03", "Mobile"), (5137, "2027-02-09", "Desktop"), (5138, "2027-03-30", "Mobile"), (5139, "2026-10-14", "Mobile"), (5139, "2026-10-27", "Desktop"), (5139, "2026-12-07", "Mobile"), (5139, "2026-12-15", "Tablet"), (5139, "2027-05-02", "Mobile"), (5140, "2027-01-14", "Mobile"), (5142, "2026-10-26", "Desktop"), (5142, "2026-11-10", "Mobile"), (5142, "2027-03-01", "Desktop"), (5142, "2027-05-08", "Desktop"), (5143, "2026-10-13", "Mobile"), (5144, "2026-10-24", "Mobile"), (5144, "2027-01-23", "Desktop"), (5144, "2027-01-23", "Mobile"), (5146, "2026-09-16", "Mobile"), (5146, "2026-11-22", "Mobile"), (5146, "2027-04-26", "Mobile"), (5146, "2027-05-08", "Desktop"), (5148, "2027-02-27", "Mobile"), (5149, "2027-01-11", "Desktop"), (5149, "2027-05-06", "Mobile"), (5150, "2026-11-08", "Desktop"), (5150, "2026-12-16", "Mobile"), (5150, "2027-04-23", "Mobile"), (5152, "2027-01-15", "Mobile"), (5153, "2026-09-28", "Tablet"), (5153, "2026-11-16", "Desktop"), (5153, "2026-12-09", "Tablet"), (5153, "2027-03-14", "Tablet"), (5154, "2026-10-11", "Smart TV"), (5154, "2026-12-10", "Mobile"), (5154, "2026-12-10", "Smart TV"), (5154, "2026-12-24", "Tablet"), (5154, "2027-01-18", "Desktop"), (5154, "2027-01-27", "Desktop"), (5156, "2026-10-05", "Mobile"), (5156, "2026-10-12", "Desktop"), (5156, "2026-10-12", "Mobile"), (5156, "2026-12-24", "Mobile"), (5156, "2027-05-15", "Desktop"), (5156, "2027-05-22", "Desktop"), (5157, "2026-10-16", "Mobile"), (5158, "2026-09-29", "Desktop"), (5158, "2026-09-29", "Mobile"), (5159, "2027-02-12", "Tablet"), (5160, "2026-09-27", "Desktop"), (5160, "2026-10-16", "Smart TV"), (5160, "2026-11-05", "Tablet"), (5160, "2027-01-20", "Desktop"), (5160, "2027-03-09", "Desktop"), (5161, "2026-10-22", "Mobile"), (5161, "2026-10-22", "Smart TV"), (5161, "2026-10-28", "Mobile"), (5162, "2026-10-17", "Desktop"), (5162, "2026-12-26", "Mobile"), (5163, "2026-12-14", "Desktop"), (5164, "2027-04-07", "Smart TV"), (5165, "2027-01-24", "Desktop"), (5165, "2027-01-24", "Tablet"), (5165, "2027-02-27", "Smart TV"), (5165, "2027-03-30", "Desktop"), (5168, "2027-05-31", "Mobile"), (5169, "2027-03-15", "Mobile"), (5171, "2026-10-24", "Smart TV"), (5171, "2027-05-02", "Mobile"), (5172, "2027-01-31", "Mobile"), (5173, "2026-11-04", "Mobile"), (5173, "2026-11-21", "Desktop"), (5174, "2026-12-06", "Mobile"), (5174, "2027-01-21", "Mobile"), (5174, "2027-05-20", "Mobile"), (5175, "2027-02-28", "Desktop"), (5176, "2027-01-08", "Desktop"), (5176, "2027-02-04", "Desktop"), (5176, "2027-02-04", "Mobile"), (5176, "2027-05-21", "Mobile"), (5177, "2027-01-18", "Mobile"), (5177, "2027-03-25", "Mobile"), (5178, "2026-12-30", "Smart TV"), (5178, "2027-05-17", "Desktop"), (5179, "2026-12-29", "Tablet"), (5179, "2027-03-23", "Mobile"), (5179, "2027-04-05", "Mobile"), (5179, "2027-05-10", "Desktop"), (5179, "2027-05-17", "Tablet"), (5180, "2027-01-17", "Tablet"), (5180, "2027-01-22", "Desktop"), (5180, "2027-01-22", "Mobile"), (5181, "2026-12-06", "Desktop"), (5181, "2026-12-06", "Mobile"), (5181, "2027-01-22", "Smart TV"), (5181, "2027-02-07", "Mobile"), (5181, "2027-02-27", "Tablet"), (5184, "2027-03-31", "Desktop"), (5185, "2027-05-16", "Desktop"), (5186, "2027-01-21", "Mobile"), (5187, "2027-02-10", "Mobile"), (5187, "2027-03-14", "Mobile"), (5187, "2027-05-05", "Mobile"), (5187, "2027-05-16", "Desktop"), (5187, "2027-05-16", "Smart TV"), (5188, "2026-11-13", "Desktop"), (5188, "2026-12-31", "Mobile"), (5189, "2027-01-16", "Tablet"), (5189, "2027-04-02", "Desktop"), (5189, "2027-04-03", "Tablet"), (5189, "2027-05-20", "Desktop"), (5190, "2027-01-19", "Mobile"), (5190, "2027-02-16", "Desktop"), (5190, "2027-04-05", "Mobile"), (5192, "2027-01-13", "Tablet"), (5192, "2027-02-13", "Smart TV"), (5193, "2027-02-01", "Smart TV"), (5193, "2027-05-29", "Tablet"), (5194, "2027-01-29", "Smart TV"), (5194, "2027-04-05", "Desktop"), (5194, "2027-04-06", "Mobile"), (5194, "2027-05-01", "Mobile"), (5196, "2027-02-24", "Desktop"), (5196, "2027-03-01", "Tablet"), (5196, "2027-04-29", "Mobile"), (5196, "2027-05-18", "Desktop"), (5197, "2026-11-11", "Mobile"), (5197, "2027-04-09", "Tablet"), (5199, "2027-01-25", "Smart TV"), (5200, "2026-11-25", "Desktop"), (5200, "2026-11-25", "Mobile"), (5201, "2026-12-08", "Desktop"), (5201, "2027-03-08", "Mobile"), (5201, "2027-03-08", "Tablet"), (5201, "2027-03-30", "Desktop"), (5201, "2027-04-17", "Mobile"), (5201, "2027-04-17", "Tablet"), (5201, "2027-05-04", "Tablet"), (5202, "2027-03-04", "Desktop"), (5204, "2027-02-19", "Tablet"), (5205, "2026-12-25", "Desktop"), (5205, "2027-01-24", "Desktop"), (5205, "2027-02-04", "Mobile"), (5205, "2027-02-04", "Smart TV"), (5205, "2027-03-03", "Desktop"), (5205, "2027-04-29", "Mobile"), (5206, "2026-12-20", "Mobile"), (5207, "2026-12-28", "Tablet"), (5207, "2027-01-11", "Mobile"), (5209, "2027-03-03", "Tablet"), (5211, "2027-04-14", "Mobile"), (5213, "2027-04-15", "Desktop"), (5213, "2027-04-15", "Mobile"), (5214, "2027-01-05", "Mobile"), (5214, "2027-01-10", "Desktop"), (5214, "2027-01-16", "Mobile"), (5214, "2027-04-18", "Mobile"), (5216, "2027-02-12", "Tablet"), (5218, "2027-01-29", "Smart TV"), (5218, "2027-02-11", "Mobile"), (5218, "2027-04-03", "Smart TV"), (5218, "2027-05-14", "Mobile"), (5220, "2026-12-23", "Smart TV"), (5220, "2027-02-15", "Tablet"), (5220, "2027-02-23", "Mobile"), (5220, "2027-04-06", "Tablet"), (5221, "2026-12-08", "Mobile"), (5221, "2026-12-13", "Desktop"), (5221, "2026-12-13", "Smart TV"), (5221, "2027-01-26", "Desktop"), (5221, "2027-02-24", "Desktop"), (5221, "2027-02-24", "Tablet"), (5222, "2026-12-23", "Tablet"), (5222, "2027-03-27", "Smart TV"), (5222, "2027-05-17", "Desktop"), (5223, "2026-12-29", "Tablet"), (5223, "2027-05-20", "Desktop"), (5223, "2027-05-20", "Mobile"), (5225, "2027-03-12", "Mobile"), (5225, "2027-05-25", "Mobile"), (5226, "2026-12-16", "Mobile"), (5226, "2026-12-23", "Smart TV"), (5226, "2027-01-14", "Mobile"), (5226, "2027-04-10", "Mobile"), (5226, "2027-04-28", "Mobile"), (5227, "2027-01-05", "Tablet"), (5227, "2027-02-03", "Desktop"), (5228, "2027-02-20", "Smart TV"), (5228, "2027-04-19", "Tablet"), (5229, "2027-01-07", "Mobile"), (5229, "2027-02-03", "Tablet"), (5229, "2027-02-22", "Desktop"), (5229, "2027-05-05", "Mobile"), (5230, "2026-12-30", "Tablet"), (5230, "2027-01-11", "Desktop"), (5230, "2027-03-03", "Desktop"), (5230, "2027-03-03", "Mobile"), (5230, "2027-05-29", "Mobile"), (5232, "2027-01-03", "Mobile"), (5233, "2027-02-16", "Mobile"), (5233, "2027-02-26", "Mobile"), (5233, "2027-03-12", "Tablet"), (5233, "2027-05-27", "Smart TV"), (5234, "2027-01-11", "Mobile"), (5234, "2027-01-24", "Desktop"), (5234, "2027-03-01", "Desktop"), (5234, "2027-03-01", "Mobile"), (5234, "2027-05-12", "Smart TV"), (5236, "2026-12-30", "Tablet"), (5237, "2027-01-08", "Tablet"), (5238, "2027-02-21", "Mobile"), (5238, "2027-02-21", "Smart TV"), (5239, "2027-01-23", "Tablet"), (5239, "2027-04-11", "Mobile"), (5239, "2027-04-16", "Desktop"), (5239, "2027-04-16", "Mobile"), (5240, "2027-03-18", "Mobile"), (5240, "2027-03-18", "Smart TV"), (5241, "2027-01-23", "Desktop"), (5241, "2027-04-24", "Mobile"), (5242, "2027-01-13", "Mobile"), (5242, "2027-01-13", "Smart TV"), (5244, "2027-01-09", "Desktop"), (5244, "2027-03-31", "Desktop"), (5244, "2027-04-29", "Desktop"), (5244, "2027-05-05", "Desktop"), (5245, "2027-01-21", "Smart TV"), (5246, "2027-04-23", "Desktop"), (5248, "2027-01-14", "Desktop"), (5248, "2027-02-05", "Mobile"), (5248, "2027-03-24", "Mobile"), (5248, "2027-05-14", "Smart TV"), (5249, "2027-05-17", "Tablet"), (5251, "2027-03-03", "Desktop"), (5251, "2027-05-10", "Mobile"), (5252, "2027-02-23", "Desktop"), (5252, "2027-03-11", "Tablet"), (5252, "2027-03-21", "Mobile"), (5252, "2027-04-19", "Desktop"), (5252, "2027-04-19", "Smart TV"), (5254, "2027-02-19", "Mobile"), (5254, "2027-02-24", "Mobile"), (5254, "2027-04-05", "Smart TV"), (5255, "2027-04-20", "Mobile"), (5255, "2027-04-20", "Smart TV"), (5257, "2027-01-21", "Mobile"), (5257, "2027-04-05", "Mobile"), (5257, "2027-05-14", "Mobile"), (5258, "2027-03-07", "Tablet"), (5258, "2027-04-29", "Smart TV"), (5259, "2027-02-26", "Mobile"), (5259, "2027-05-21", "Mobile"), (5260, "2027-02-19", "Desktop"), (5260, "2027-02-19", "Mobile"), (5260, "2027-03-08", "Mobile"), (5260, "2027-03-08", "Tablet"), (5261, "2027-03-18", "Desktop"), (5261, "2027-04-01", "Tablet"), (5261, "2027-04-20", "Mobile"), (5262, "2027-02-02", "Mobile"), (5262, "2027-02-11", "Tablet"), (5262, "2027-03-14", "Mobile"), (5262, "2027-04-27", "Tablet"), (5262, "2027-04-30", "Smart TV"), (5264, "2027-02-26", "Desktop"), (5264, "2027-02-26", "Mobile"), (5264, "2027-02-28", "Mobile"), (5264, "2027-03-16", "Tablet"), (5264, "2027-04-19", "Mobile"), (5265, "2027-05-27", "Mobile"), (5266, "2027-02-14", "Mobile"), (5267, "2027-02-11", "Desktop"), (5267, "2027-03-07", "Mobile"), (5267, "2027-04-10", "Mobile"), (5270, "2027-03-26", "Mobile"), (5270, "2027-03-26", "Tablet"), (5270, "2027-04-09", "Smart TV"), (5270, "2027-04-25", "Mobile"), (5270, "2027-05-08", "Tablet"), (5271, "2027-03-05", "Smart TV"), (5271, "2027-03-27", "Desktop"), (5271, "2027-04-10", "Desktop"), (5271, "2027-04-10", "Mobile"), (5272, "2027-03-28", "Mobile"), (5273, "2027-05-15", "Mobile"), (5274, "2027-03-01", "Desktop"), (5274, "2027-04-28", "Mobile"), (5274, "2027-05-23", "Mobile"), (5276, "2027-02-23", "Mobile"), (5276, "2027-03-12", "Mobile"), (5276, "2027-03-13", "Mobile"), (5276, "2027-04-12", "Desktop"), (5276, "2027-05-01", "Desktop"), (5276, "2027-05-01", "Mobile"), (5277, "2027-05-23", "Mobile"), (5277, "2027-05-31", "Desktop"), (5279, "2027-03-19", "Mobile"), (5279, "2027-03-23", "Mobile"), (5279, "2027-03-23", "Tablet"), (5279, "2027-04-07", "Mobile"), (5280, "2027-02-18", "Mobile"), (5280, "2027-04-02", "Desktop"), (5280, "2027-04-02", "Mobile"), (5280, "2027-04-08", "Mobile"), (5280, "2027-04-20", "Tablet"), (5280, "2027-04-23", "Desktop"), (5280, "2027-04-23", "Tablet"), (5281, "2027-05-20", "Mobile"), (5281, "2027-05-21", "Desktop"), (5281, "2027-05-21", "Tablet"), (5282, "2027-02-22", "Desktop"), (5282, "2027-02-23", "Tablet"), (5283, "2027-03-04", "Tablet"), (5284, "2027-05-12", "Mobile"), (5285, "2027-03-01", "Smart TV"), (5285, "2027-05-23", "Tablet"), (5286, "2027-03-31", "Mobile"), (5286, "2027-04-15", "Mobile"), (5286, "2027-04-20", "Mobile"), (5286, "2027-04-22", "Mobile"), (5288, "2027-04-04", "Mobile"), (5288, "2027-04-05", "Mobile"), (5288, "2027-04-23", "Desktop"), (5288, "2027-05-14", "Mobile"), (5288, "2027-05-19", "Mobile"), (5290, "2027-04-23", "Tablet"), (5290, "2027-05-15", "Mobile"), (5291, "2027-03-18", "Desktop"), (5291, "2027-03-18", "Tablet"), (5291, "2027-03-25", "Desktop"), (5291, "2027-04-06", "Mobile"), (5291, "2027-05-04", "Mobile"), (5291, "2027-05-14", "Mobile"), (5292, "2027-03-27", "Desktop"), (5292, "2027-05-06", "Mobile"), (5293, "2027-03-08", "Mobile"), (5293, "2027-03-08", "Tablet"), (5293, "2027-04-06", "Smart TV"), (5293, "2027-04-13", "Mobile"), (5293, "2027-04-27", "Mobile"), (5294, "2027-03-11", "Desktop"), (5294, "2027-03-11", "Mobile"), (5294, "2027-04-11", "Desktop"), (5294, "2027-04-17", "Mobile"), (5295, "2027-04-23", "Mobile"), (5296, "2027-04-02", "Smart TV"), (5296, "2027-05-06", "Tablet"), (5297, "2027-03-10", "Desktop"), (5297, "2027-03-16", "Mobile"), (5297, "2027-03-17", "Mobile"), (5297, "2027-03-18", "Mobile"), (5297, "2027-05-01", "Smart TV"), (5298, "2027-04-11", "Mobile"), (5298, "2027-05-29", "Desktop"), (5298, "2027-05-29", "Mobile"), (5299, "2027-04-02", "Tablet"), (5299, "2027-05-29", "Desktop"), (5299, "2027-05-31", "Desktop"), (5300, "2027-03-22", "Desktop"), (5300, "2027-04-13", "Desktop"), (5300, "2027-04-20", "Tablet"), (5301, "2027-03-25", "Mobile"), (5301, "2027-04-23", "Mobile"), (5301, "2027-05-05", "Desktop"), (5301, "2027-05-19", "Mobile"), (5302, "2027-05-02", "Desktop"), (5303, "2027-04-03", "Mobile"), (5303, "2027-04-27", "Mobile"), (5304, "2027-03-21", "Mobile"), (5304, "2027-04-14", "Desktop"), (5304, "2027-04-20", "Mobile"), (5304, "2027-05-10", "Mobile"), (5305, "2027-04-04", "Mobile"), (5305, "2027-04-28", "Smart TV"), (5305, "2027-05-28", "Desktop"), (5305, "2027-05-28", "Mobile"), (5306, "2027-05-08", "Tablet"), (5306, "2027-05-15", "Desktop"), (5307, "2027-03-23", "Tablet"), (5308, "2027-05-16", "Smart TV"), (5309, "2027-03-30", "Mobile"), (5309, "2027-04-26", "Tablet"), (5309, "2027-05-04", "Tablet"), (5309, "2027-05-18", "Desktop"), (5309, "2027-05-18", "Mobile"), (5311, "2027-04-09", "Mobile"), (5311, "2027-05-13", "Desktop"), (5311, "2027-05-21", "Mobile"), (5312, "2027-03-30", "Smart TV"), (5312, "2027-04-21", "Mobile"), (5312, "2027-05-02", "Mobile"), (5312, "2027-05-11", "Tablet"), (5312, "2027-06-01", "Mobile"), (5314, "2027-05-01", "Desktop"), (5314, "2027-06-01", "Desktop"), (5315, "2027-05-25", "Mobile"), (5315, "2027-05-27", "Mobile"), (5316, "2027-04-21", "Mobile"), (5316, "2027-05-21", "Tablet"), (5317, "2027-04-29", "Desktop"), (5317, "2027-05-13", "Desktop"), (5317, "2027-05-17", "Mobile"), (5317, "2027-05-20", "Tablet"), (5318, "2027-05-02", "Tablet"), (5318, "2027-05-05", "Desktop"), (5320, "2027-05-13", "Mobile"), (5320, "2027-05-13", "Tablet"), (5321, "2027-05-10", "Desktop"), (5321, "2027-05-10", "Tablet"), (5322, "2027-04-28", "Mobile"), (5322, "2027-05-01", "Tablet"), (5322, "2027-05-09", "Desktop"), (5322, "2027-05-23", "Mobile"), (5323, "2027-04-18", "Desktop"), (5323, "2027-04-18", "Smart TV"), (5323, "2027-05-08", "Mobile"), (5324, "2027-04-19", "Desktop"), (5325, "2027-04-25", "Tablet"), (5325, "2027-05-08", "Smart TV"), (5326, "2027-04-26", "Mobile"), (5326, "2027-05-13", "Mobile"), (5328, "2027-05-16", "Mobile"), (5328, "2027-05-17", "Mobile"), (5328, "2027-05-21", "Mobile"), (5329, "2027-05-13", "Desktop"), (5330, "2027-04-27", "Mobile"), (5330, "2027-05-02", "Smart TV"), (5330, "2027-05-03", "Desktop"), (5330, "2027-05-09", "Tablet"), (5331, "2027-04-24", "Mobile"), (5331, "2027-05-08", "Desktop"), (5331, "2027-05-10", "Desktop"), (5331, "2027-05-10", "Mobile"), (5333, "2027-05-02", "Mobile"), (5333, "2027-05-16", "Tablet"), (5333, "2027-05-18", "Mobile"), (5334, "2027-05-08", "Smart TV"), (5334, "2027-05-14", "Mobile"), (5334, "2027-05-27", "Mobile"), (5335, "2027-05-21", "Desktop"), (5335, "2027-05-30", "Mobile"), (5337, "2027-04-29", "Desktop"), (5337, "2027-05-01", "Mobile"), (5338, "2027-05-08", "Mobile"), (5338, "2027-05-09", "Smart TV"), (5338, "2027-05-19", "Mobile")')

    # cur.execute('INSERT INTO users (name, created_at, countries) VALUES ("Eleni Markopoulos", "2026-06-01", "Greece"), ("Christina Kanellos", "2026-06-02", "Greece"), ("Klara Grigoriou", "2026-06-03", "Greece"), ("Christina Skouras", "2026-06-04", "Greece"), ("Leonidas Angelopoulos", "2026-06-06", "Greece"), ("Zoi Koronaios", "2026-06-06", "Greece"), ("Anastasia Kostopoulos", "2026-06-08", "Greece"), ("Petros Mylonas", "2026-06-09", "Greece"), ("Aris Georgiadou", "2026-06-10", "Greece"), ("Eleftheria Oikonomou", "2026-06-11", "Greece"), ("Evangelia Papadopoulos", "2026-06-13", "Greece"), ("Dimitris Koukoulis", "2026-06-14", "Greece"), ("Dimitris Lambrou", "2026-06-15", "Greece"), ("Marina Skouras", "2026-06-16", "Greece"), ("Athanasios Fotopoulou", "2026-06-18", "Greece"), ("Leonidas Lambrou", "2026-06-19", "Greece"), ("Vicky Ziogas", "2026-06-19", "Greece"), ("Konstantina Tsakiridou", "2026-06-21", "Greece"), ("Vaggelis Vasilopoulos", "2026-06-21", "Greece"), ("Giorgos Papadopoulou", "2026-06-23", "Greece"), ("Rania Kotsi", "2026-06-26", "Greece"), ("Evgenia Papadopoulos", "2026-06-27", "Greece"), ("Ilias Voutsas", "2026-06-27", "Greece"), ("Konstantina Koronaios", "2026-06-30", "Greece"), ("Pavlos Makri", "2026-06-30", "Greece"), ("Nefeli Paraskevopoulou", "2026-07-02", "Greece"), ("Spyros Sotiropoulou", "2026-07-03", "Greece"), ("Danai Kosta", "2026-07-03", "Greece"), ("Sakis Koronaios", "2026-07-05", "Greece"), ("Andreas Angelopoulos", "2026-07-07", "Greece"), ("Alexandros Nikolaidis", "2026-07-08", "Greece"), ("Marina Oikonomou", "2026-07-09", "Greece"), ("Vasilis Fotopoulou", "2026-07-10", "Greece"), ("Pavlos Patsi", "2026-07-11", "Greece"), ("Katerina Theodorou", "2026-07-11", "Greece"), ("Panagiotis Marinou", "2026-07-14", "Greece"), ("Antigoni Theodoridou", "2026-07-15", "Greece"), ("Sotiris Tsoukalas", "2026-07-16", "Greece"), ("Kyriaki Theodoridou", "2026-07-18", "Greece"), ("Vasilis Kostopoulos", "2026-07-18", "Greece"), ("Evangelos Theodorou", "2026-07-18", "Greece"), ("Evgenia Ntouma", "2026-07-22", "Greece"), ("Nefeli Makri", "2026-07-22", "Greece"), ("Dionysis Tsimpidi", "2026-07-22", "Greece"), ("Marina Koutroumpis", "2026-07-24", "Greece"), ("Thanos Oikonomou", "2026-07-24", "Greece"), ("Vaggelis Tsolakis", "2026-07-27", "Greece"), ("Gerasimos Papadopoulou", "2026-07-27", "Greece"), ("Stavros Fotiadis", "2026-07-28", "Greece"), ("Panagiotis Manolopoulou", "2026-07-30", "Greece"), ("Sotiris Stamou", "2026-07-31", "Greece"), ("Christina Drakou", "2026-08-02", "Greece"), ("Stella Panagiotopoulos", "2026-08-03", "Greece"), ("Emmanouil Chatzis", "2026-08-04", "Greece"), ("Antonis Katsarou", "2026-08-04", "Greece"), ("Nefeli Bakirtzi", "2026-08-07", "Greece"), ("Odysseas Politis", "2026-08-07", "Greece"), ("Melina Katsarou", "2026-08-09", "Greece"), ("Antonis Balafas", "2026-08-10", "Greece"), ("Haris Stamou", "2026-08-11", "Greece"), ("Periklis Ioannidis", "2026-08-13", "Greece"), ("Giorgos Nikolaidis", "2026-08-14", "Greece"), ("Marilena Oikonomou", "2026-08-15", "Greece"), ("Katerina Giannopoulos", "2026-08-17", "Greece"), ("Aikaterini Ioannidis", "2026-08-17", "Greece"), ("Petros Kanellos", "2026-08-19", "Greece"), ("Panagiota Kallergi", "2026-08-20", "Greece"), ("Aikaterini Ziogas", "2026-08-21", "Greece"), ("Christos Tsolakis", "2026-08-23", "Greece"), ("Daphne Sotiropoulou", "2026-08-24", "Greece"), ("Grigoris Politis", "2026-08-25", "Greece"), ("Sofia Michailidou", "2026-08-26", "Greece"), ("Klara Economou", "2026-08-27", "Greece"), ("Eirini Ziogas", "2026-08-30", "Greece"), ("Kostas Charalampous", "2026-08-30", "Greece"), ("Spyros Tsioumas", "2026-08-30", "Greece"), ("Anna Doukas", "2026-08-31", "Greece"), ("Despoina Daskalakis", "2026-09-01", "Greece"), ("Irini Panagiotopoulos", "2026-09-04", "Greece"), ("Chrysa Georgiadou", "2026-09-05", "Greece"), ("Michalis Sideris", "2026-09-06", "Greece"), ("Marilena Kosta", "2026-09-07", "Greece"), ("Markos Georgiou", "2026-09-09", "Greece"), ("Konstantinos Angelopoulos", "2026-09-09", "Greece"), ("Antigoni Pavlidou", "2026-09-11", "Greece"), ("Pavlos Oikonomou", "2026-09-12", "Greece"), ("Nikitas Vasilopoulos", "2026-09-14", "Greece"), ("Sakis Papadimitriou", "2026-09-15", "Greece"), ("Myrto Kyriakou", "2026-09-15", "Greece"), ("Zoi Kallergi", "2026-09-17", "Greece"), ("Glykeria Kouris", "2026-09-18", "Greece"), ("Niki Kouris", "2026-09-19", "Greece"), ("Iraklis Karagiannis", "2026-09-20", "Greece"), ("Maria Pavlidou", "2026-09-22", "Greece"), ("Ioanna Politis", "2026-09-23", "Greece"), ("Georgia Kallergi", "2026-09-24", "Greece"), ("Evangelos Vasileiou", "2026-09-26", "Greece"), ("Marina Kotsi", "2026-09-27", "Greece"), ("Stefanos Arvaniti", "2026-09-29", "Greece"), ("Antonis Kanellos", "2026-09-29", "Greece"), ("Michalis Papageorgiou", "2026-10-01", "Greece"), ("Myrto Poulos", "2026-10-02", "Greece"), ("Lydia Kefala", "2026-10-03", "Greece"), ("Thanos Kosta", "2026-10-03", "Greece"), ("Grigoris Economou", "2026-10-05", "Greece"), ("Lefteris Kontos", "2026-10-07", "Greece"), ("Dionysis Kotsi", "2026-10-08", "Greece"), ("Chrysa Manolopoulou", "2026-10-10", "Greece"), ("Pavlos Michailidou", "2026-10-10", "Greece"), ("Vaggelis Papadimitriou", "2026-10-11", "Greece"), ("Marios Politis", "2026-10-13", "Greece"), ("Odysseas Kallergi", "2026-10-13", "Greece"), ("Panagiotis Skouras", "2026-10-15", "Greece"), ("Theodoros Konstantinidis", "2026-10-17", "Greece"), ("Anastasia Nikolaidis", "2026-10-18", "Greece"), ("Leonidas Papadopoulos", "2026-10-19", "Greece"), ("Aikaterini Demetriou", "2026-10-20", "Greece"), ("Emmanouil Angelopoulos", "2026-10-21", "Greece"), ("Aikaterini Mylonas", "2026-10-23", "Greece"), ("Eirini Gikas", "2026-10-24", "Greece"), ("Achilleas Mavridis", "2026-10-24", "Greece"), ("Charis Nikolaidis", "2026-10-26", "Greece"), ("Gerasimos Samara", "2026-10-26", "Greece"), ("Konstantinos Nikolaidis", "2026-10-29", "Greece"), ("Athanasios Grigoriou", "2026-10-30", "Greece"), ("Pavlos Vasilopoulos", "2026-10-31", "Greece"), ("Odysseas Georgiou", "2026-11-02", "Greece"), ("Dimitra Kotsi", "2026-11-03", "Greece"), ("Katerina Karagiannis", "2026-11-03", "Greece"), ("Sofia Balafas", "2026-11-05", "Greece"), ("Styliani Athanasiou", "2026-11-06", "Greece"), ("Styliani Doukas", "2026-11-07", "Greece"), ("Paraskevi Skouras", "2026-11-09", "Greece"), ("Theodoros Fotopoulou", "2026-11-10", "Greece"), ("Periklis Georgiadou", "2026-11-12", "Greece"), ("Antigoni Kefala", "2026-11-12", "Greece"), ("Anna Stergiou", "2026-11-13", "Greece"), ("Stefanos Demetriou", "2026-11-14", "Greece"), ("Danai Marinou", "2026-11-17", "Greece"), ("Achilleas Oikonomou", "2026-11-17", "Greece"), ("Markos Kallergi", "2026-11-18", "Greece"), ("Spyros Paraskevopoulou", "2026-11-19", "Greece"), ("Marios Antoniou", "2026-11-20", "Greece"), ("Orestis Charalampous", "2026-11-23", "Greece"), ("Niki Kanellos", "2026-11-23", "Greece"), ("Konstantinos Raptis", "2026-11-24", "Greece"), ("Eleni Diamantidis", "2026-11-27", "Greece"), ("Aikaterini Raptis", "2026-11-27", "Greece"), ("Gerasimos Voutsas", "2026-11-28", "Greece"), ("Thanos Pouliou", "2026-11-29", "Greece"), ("Zoi Tsolakis", "2026-11-30", "Greece"), ("Kalliopi Andreou", "2026-12-02", "Greece"), ("Stefanos Diamantidis", "2026-12-02", "Greece"), ("Theodora Makri", "2026-12-04", "Greece"), ("Antigoni Demetriou", "2026-12-04", "Greece"), ("Odysseas Kanellos", "2026-12-07", "Greece"), ("Daphne Antoniou", "2026-12-08", "Greece"), ("Iakovos Petropoulou", "2026-12-09", "Greece"), ("Vicky Antoniou", "2026-12-10", "Greece"), ("Giannis Raptis", "2026-12-12", "Greece"), ("Andreas Stergiou", "2026-12-13", "Greece"), ("Dionysis Papadaki", "2026-12-14", "Greece"), ("Despoina Konstantinidis", "2026-12-15", "Greece"), ("Danai Arvaniti", "2026-12-16", "Greece"), ("Panagiota Makri", "2026-12-19", "Greece"), ("Georgia Ioannidis", "2026-12-19", "Greece"), ("Alexandros Drakou", "2026-12-20", "Greece"), ("Styliani Pavlidou", "2026-12-21", "Greece"), ("Vasiliki Doukas", "2026-12-22", "Greece"), ("Athanasios Raptis", "2026-12-24", "Greece"), ("Marilena Fotiadis", "2026-12-26", "Greece"), ("Anna Andreou", "2026-12-26", "Greece"), ("Antonis Lappa", "2026-12-26", "Greece"), ("Niki Papadopoulou", "2026-12-29", "Greece"), ("Petros Papanikolaou", "2026-12-29", "Greece"), ("Niki Pavlidou", "2026-12-31", "Greece"), ("Theodoros Triantafyllou", "2027-01-01", "Greece"), ("Stratos Nikolaidis", "2027-01-01", "Greece"), ("Charalampos Stergiou", "2027-01-04", "Greece"), ("Antonis Kontos", "2027-01-06", "Greece"), ("Thanos Vasilopoulos", "2027-01-07", "Greece"), ("Odysseas Karampelas", "2027-01-08", "Greece"), ("Olga Stamou", "2027-01-08", "Greece"), ("Kalliopi Mylonas", "2027-01-09", "Greece"), ("Marilena Politis", "2027-01-10", "Greece"), ("Markos Karampelas", "2027-01-12", "Greece"), ("Spyros Kalogeropoulos", "2027-01-13", "Greece"), ("Evangelia Economou", "2027-01-15", "Greece"), ("Charalampos Tsakiridou", "2027-01-17", "Greece"), ("Melina Grigoriou", "2026-01-17", "Greece"), ("Antigoni Antoniou", "2027-01-19", "Greece"), ("Thanos Samara", "2027-01-20", "Greece"), ("Iraklis Oikonomou", "2027-01-20", "Greece"), ("Antonis Kyriakou", "2027-01-21", "Greece"), ("Antonis Kostopoulos", "2027-01-24", "Greece"), ("Tasos Lambrou", "2027-01-24", "Greece"), ("Leonidas Arvaniti", "2027-01-26", "Greece"), ("Dimitra Papageorgiou", "2027-01-27", "Greece"), ("Nikos Manolopoulou", "2027-01-28", "Greece"), ("Orestis Christodoulou", "2027-01-29", "Greece"), ("Daphne Manolopoulou", "2027-01-30", "Greece"), ("Orestis Balafas", "2027-02-01", "Greece"), ("Odysseas Lambrou", "2027-02-02", "Greece"), ("Giorgos Charalampous", "2027-02-03", "Greece"), ("Aikaterini Pouliou", "2027-02-03", "Greece"), ("Kyriaki Kouris", "2027-02-06", "Greece"), ("Iraklis Ntouma", "2027-02-07", "Greece"), ("Anna Petropoulou", "2027-02-08", "Greece"), ("Dimitra Karampelas", "2027-02-10", "Greece"), ("Ilias Sideris", "2027-02-10", "Greece"), ("Eleni Balafas", "2027-02-11", "Greece"), ("Myrto Tsimpidi", "2027-02-13", "Greece"), ("Achilleas Tsoukalas", "2027-02-15", "Greece"), ("Marios Papanikolaou", "2027-02-15", "Greece"), ("Iraklis Pouliou", "2027-02-16", "Greece"), ("Athanasios Alexiou", "2027-02-18", "Greece"), ("Eleni Tsolakis", "2027-02-19", "Greece"), ("Chrysa Bakirtzi", "2027-02-20", "Greece"), ("Markos Charalampous", "2027-02-21", "Greece"), ("Niki Kotsi", "2027-02-24", "Greece"), ("Dionysis Papadopoulou", "2027-02-24", "Greece"), ("Daphne Economou", "2027-02-25", "Greece"), ("Giannis Grigoriou", "2027-02-26", "Greece"), ("Iakovos Economou", "2027-02-27", "Greece"), ("Myrto Koronaios", "2027-03-01", "Greece"), ("Vicky Manolopoulou", "2027-03-01", "Greece"), ("Stratos Kotsi", "2027-03-03", "Greece"), ("Myrto Kefala", "2027-03-04", "Greece"), ("Melina Markopoulos", "2027-03-06", "Greece"), ("Christina Kallergi", "2027-03-07", "Greece"), ("Periklis Tsimpidi", "2027-03-08", "Greece"), ("Vaggelis Papanikolaou", "2027-03-08", "Greece"), ("Melina Andreou", "2027-03-11", "Greece"), ("Andreas Lappa", "2027-03-12", "Greece"), ("Grigoris Balafas", "2027-03-13", "Greece"), ("Stella Konstantinidis", "2027-03-14", "Greece"), ("Alexandra Koutroumpis", "2027-03-15", "Greece"), ("Rania Kalogeropoulos", "2027-03-17", "Greece"), ("Achilleas Theodorou", "2027-03-19", "Greece"), ("Stella Pappas", "2027-03-20", "Greece"), ("Despoina Marinou", "2027-03-20", "Greece"), ("Thanos Triantafyllou", "2027-03-21", "Greece"), ("Thanos Paraskevopoulou", "2027-03-24", "Greece"), ("Evangelos Ntouma", "2027-03-25", "Greece"), ("Klara Athanasiou", "2027-03-25", "Greece"), ("Theodora Georgiou", "2027-03-25", "Greece"), ("Periklis Daskalakis", "2027-03-28", "Greece"), ("Vaggelis Konstantinidis", "2027-03-28", "Greece"), ("Klara Karagiannis", "2027-03-30", "Greece"), ("Kostas Papageorgiou", "2027-04-01", "Greece"), ("Vasiliki Vlahou", "2027-04-03", "Greece"), ("Alexandra Kouris", "2027-04-03", "Greece"), ("Zoi Vasilopoulos", "2027-04-03", "Greece"), ("Konstantinos Charalampous", "2027-04-06", "Greece"), ("Charalampos Georgiadou", "2027-04-06", "Greece"), ("Antigoni Chatzis", "2027-04-08", "Greece"), ("Odysseas Karagiannis", "2027-04-08", "Greece"), ("Lefteris Stamou", "2027-04-09", "Greece"), ("Iraklis Papageorgiou", "2027-04-11", "Greece"), ("Thanos Michailidou", "2027-04-13", "Greece"), ("Alexandros Manolopoulou", "2027-04-13", "Greece"), ("Lefteris Tsolakis", "2027-04-15", "Greece"), ("Haris Raptis", "2027-04-16", "Greece"), ("Maria Fotiadis", "2027-04-17", "Greece"), ("Niki Papadaki", "2027-04-19", "Greece"), ("Marilena Theodorou", "2027-04-20", "Greece"), ("Rania Grigoriou", "2027-04-20", "Greece"), ("Aikaterini Markopoulos", "2027-04-21", "Greece"), ("Sotiris Pappas", "2027-04-22", "Greece"), ("Antigoni Papadopoulos", "2027-04-26", "Greece"), ("Haris Triantafyllou", "2027-04-26", "Greece"), ("Despoina Kouris", "2027-04-27", "Greece"), ("Sakis Arvaniti", "2027-04-28", "Greece"), ("Kyriaki Tsioumas", "2027-04-30", "Greece"), ("Leonidas Gavalas", "2027-05-01", "Greece"), ("Anastasia Skouras", "2027-05-01", "Greece"), ("Charalampos Tsimpidi", "2027-05-04", "Greece"), ("Panagiotis Karampelas", "2027-05-04", "Greece"), ("Panagiota Kosta", "2027-05-06", "Greece"), ("Maria Pappas", "2027-05-06", "Greece"), ("Iakovos Papanikolaou", "2027-05-08", "Greece"), ("Vasiliki Athanasiou", "2027-05-09", "Greece"), ("Iakovos Gikas", "2027-05-10", "Greece"), ("Tasos Papadopoulos", "2027-05-12", "Greece"), ("Despoina Doukas", "2027-05-13", "Greece"), ("Sotiris Pavlidou", "2027-05-14", "Greece"), ("Leonidas Giannopoulos", "2027-05-15", "Greece"), ("Melina Nikolaidis", "2027-05-16", "Greece"), ("Alkiviadis Papanikolaou", "2027-05-17", "Greece"), ("Aikaterini Poulos", "2027-05-18", "Greece"), ("Manolis Galanis", "2027-05-21", "Greece"), ("Orestis Daskalakis", "2027-05-22", "Greece"), ("Emmanouil Lazaridou", "2027-05-22", "Greece"), ("Thanos Gavalas", "2027-05-24", "Greece"), ("Nikos Athanasiou", "2027-05-24", "Greece"), ("Alexandra Kosta", "2027-05-27", "Greece"), ("Anastasia Kouris", "2027-05-27", "Greece"), ("Charalampos Konstantinidis", "2027-05-29", "Greece"), ("Manolis Kefala", "2027-05-30", "Greece"), ("Aikaterini Lappa", "2027-05-31", "Greece")')

    # cur.execute('INSERT INTO user_activity (user_id, login_date, device_category) VALUES (5067, "2026-07-24", "Desktop"), (5067, "2026-09-24", "Desktop"), (5068, "2027-01-14", "Desktop"), (5068, "2027-02-09", "Tablet"), (5068, "2027-03-30", "Tablet"), (5069, "2026-09-19", "Smart TV"), (5069, "2026-10-10", "Mobile"), (5069, "2026-12-24", "Desktop"), (5070, "2027-03-07", "Mobile"), (5071, "2026-06-18", "Mobile"), (5071, "2026-11-11", "Mobile"), (5071, "2027-03-28", "Desktop"), (5072, "2027-02-13", "Desktop"), (5072, "2027-04-10", "Desktop"), (5073, "2026-06-21", "Mobile"), (5073, "2027-03-30", "Desktop"), (5073, "2027-03-30", "Tablet"), (5075, "2026-10-05", "Mobile"), (5075, "2027-02-11", "Desktop"), (5076, "2026-10-20", "Desktop"), (5076, "2027-01-05", "Desktop"), (5076, "2027-03-20", "Mobile"), (5076, "2027-03-27", "Tablet"), (5076, "2027-05-22", "Mobile"), (5076, "2027-05-22", "Tablet"), (5077, "2026-09-24", "Desktop"), (5077, "2026-10-25", "Desktop"), (5077, "2026-12-15", "Desktop"), (5077, "2027-02-19", "Mobile"), (5077, "2027-02-19", "Tablet"), (5078, "2026-10-24", "Mobile"), (5078, "2027-01-31", "Desktop"), (5078, "2027-03-04", "Desktop"), (5079, "2026-09-22", "Smart TV"), (5079, "2027-01-11", "Desktop"), (5079, "2027-01-11", "Mobile"), (5080, "2026-08-18", "Tablet"), (5080, "2026-09-27", "Desktop"), (5080, "2026-10-22", "Mobile"), (5081, "2026-08-26", "Desktop"), (5081, "2027-02-24", "Tablet"), (5081, "2027-03-24", "Mobile"), (5082, "2026-11-22", "Desktop"), (5082, "2027-01-04", "Mobile"), (5082, "2027-01-15", "Tablet"), (5082, "2027-03-05", "Mobile"), (5082, "2027-03-05", "Tablet"), (5082, "2027-04-15", "Desktop"), (5082, "2027-04-15", "Mobile"), (5083, "2026-08-22", "Desktop"), (5083, "2027-03-02", "Mobile"), (5084, "2026-12-12", "Desktop"), (5084, "2027-02-12", "Mobile"), (5084, "2027-02-12", "Smart TV"), (5086, "2026-09-29", "Tablet"), (5086, "2027-02-11", "Desktop"), (5086, "2027-02-27", "Desktop"), (5086, "2027-05-19", "Mobile"), (5087, "2027-01-28", "Mobile"), (5087, "2027-03-24", "Mobile"), (5088, "2026-11-20", "Mobile"), (5088, "2027-01-24", "Mobile"), (5089, "2026-07-02", "Tablet"), (5089, "2026-08-17", "Mobile"), (5089, "2026-10-17", "Tablet"), (5089, "2026-10-26", "Smart TV"), (5090, "2027-04-13", "Tablet"), (5091, "2026-11-21", "Desktop"), (5091, "2027-04-11", "Desktop"), (5091, "2027-04-17", "Tablet"), (5093, "2026-08-02", "Desktop"), (5094, "2026-11-23", "Mobile"), (5094, "2026-12-12", "Mobile"), (5094, "2027-03-21", "Mobile"), (5095, "2026-07-13", "Desktop"), (5095, "2026-07-13", "Mobile"), (5095, "2026-08-04", "Smart TV"), (5095, "2026-11-14", "Tablet"), (5095, "2027-02-03", "Desktop"), (5096, "2026-10-26", "Desktop"), (5096, "2026-12-16", "Mobile"), (5096, "2027-03-01", "Smart TV"), (5096, "2027-05-08", "Mobile"), (5096, "2027-05-15", "Mobile"), (5097, "2026-09-08", "Mobile"), (5097, "2026-11-29", "Mobile"), (5097, "2026-12-03", "Mobile"), (5097, "2026-12-24", "Mobile"), (5097, "2026-12-24", "Smart TV"), (5100, "2026-07-26", "Mobile"), (5100, "2026-12-13", "Mobile"), (5100, "2027-02-14", "Mobile"), (5102, "2027-02-01", "Tablet"), (5102, "2027-04-16", "Mobile"), (5102, "2027-04-23", "Mobile"), (5103, "2027-06-01", "Tablet"), (5104, "2026-11-29", "Tablet"), (5104, "2027-01-07", "Desktop"), (5104, "2027-04-06", "Desktop"), (5104, "2027-04-06", "Smart TV"), (5105, "2026-10-02", "Mobile"), (5105, "2027-01-17", "Mobile"), (5105, "2027-02-06", "Mobile"), (5106, "2027-03-18", "Mobile"), (5106, "2027-05-12", "Desktop"), (5108, "2026-08-10", "Desktop"), (5108, "2026-09-03", "Desktop"), (5108, "2026-10-18", "Smart TV"), (5108, "2027-02-16", "Tablet"), (5108, "2027-04-15", "Mobile"), (5110, "2026-10-11", "Mobile"), (5110, "2027-04-13", "Mobile"), (5111, "2026-10-30", "Mobile"), (5111, "2027-05-24", "Mobile"), (5112, "2026-07-31", "Desktop"), (5113, "2026-10-23", "Mobile"), (5113, "2027-04-29", "Mobile"), (5116, "2026-08-02", "Mobile"), (5116, "2026-09-02", "Desktop"), (5116, "2027-02-08", "Smart TV"), (5117, "2026-09-07", "Mobile"), (5117, "2026-12-13", "Mobile"), (5117, "2027-01-02", "Tablet"), (5117, "2027-02-12", "Mobile"), (5118, "2026-09-16", "Tablet"), (5119, "2026-10-28", "Mobile"), (5119, "2027-01-16", "Desktop"), (5119, "2027-03-12", "Mobile"), (5120, "2026-11-25", "Desktop"), (5120, "2027-01-30", "Mobile"), (5120, "2027-01-31", "Desktop"), (5120, "2027-03-02", "Mobile"), (5122, "2026-10-20", "Smart TV"), (5122, "2026-12-19", "Mobile"), (5122, "2026-12-22", "Mobile"), (5122, "2027-05-13", "Mobile"), (5123, "2026-09-25", "Tablet"), (5123, "2027-01-27", "Desktop"), (5123, "2027-04-18", "Mobile"), (5124, "2026-11-06", "Desktop"), (5124, "2026-11-06", "Mobile"), (5124, "2027-03-02", "Desktop"), (5125, "2027-01-31", "Desktop"), (5125, "2027-01-31", "Tablet"), (5125, "2027-04-11", "Smart TV"), (5125, "2027-04-15", "Tablet"), (5126, "2026-09-22", "Mobile"), (5126, "2027-02-18", "Smart TV"), (5127, "2026-09-26", "Desktop"), (5127, "2026-11-09", "Desktop"), (5127, "2026-11-27", "Mobile"), (5127, "2027-01-19", "Mobile"), (5127, "2027-04-08", "Smart TV"), (5128, "2027-01-24", "Mobile"), (5128, "2027-02-05", "Tablet"), (5128, "2027-02-06", "Desktop"), (5128, "2027-02-06", "Mobile"), (5128, "2027-02-08", "Mobile"), (5129, "2027-01-03", "Desktop"), (5130, "2026-09-20", "Tablet"), (5130, "2027-03-16", "Desktop"), (5130, "2027-05-05", "Desktop"), (5130, "2027-05-05", "Mobile"), (5131, "2026-09-28", "Tablet"), (5131, "2026-11-20", "Mobile"), (5132, "2026-10-13", "Mobile"), (5132, "2026-10-13", "Tablet"), (5132, "2026-12-07", "Mobile"), (5132, "2027-03-04", "Tablet"), (5132, "2027-05-13", "Mobile"), (5133, "2027-02-22", "Desktop"), (5133, "2027-03-08", "Mobile"), (5133, "2027-05-19", "Tablet"), (5133, "2027-05-23", "Desktop"), (5134, "2026-10-31", "Desktop"), (5134, "2026-11-20", "Mobile"), (5134, "2027-01-11", "Mobile"), (5134, "2027-01-21", "Mobile"), (5135, "2026-09-08", "Desktop"), (5135, "2027-05-31", "Mobile"), (5136, "2026-11-07", "Mobile"), (5136, "2027-02-07", "Desktop"), (5136, "2027-02-07", "Mobile"), (5137, "2026-09-08", "Tablet"), (5137, "2026-11-16", "Desktop"), (5137, "2026-11-16", "Mobile"), (5137, "2027-01-03", "Mobile"), (5137, "2027-02-09", "Desktop"), (5138, "2027-03-30", "Mobile"), (5139, "2026-10-14", "Mobile"), (5139, "2026-10-27", "Desktop"), (5139, "2026-12-07", "Mobile"), (5139, "2026-12-15", "Tablet"), (5139, "2027-05-02", "Mobile"), (5140, "2027-01-14", "Mobile"), (5142, "2026-10-26", "Desktop"), (5142, "2026-11-10", "Mobile"), (5142, "2027-03-01", "Desktop"), (5142, "2027-05-08", "Desktop"), (5143, "2026-10-13", "Mobile"), (5144, "2026-10-24", "Mobile"), (5144, "2027-01-23", "Desktop"), (5144, "2027-01-23", "Mobile"), (5146, "2026-09-16", "Mobile"), (5146, "2026-11-22", "Mobile"), (5146, "2027-04-26", "Mobile"), (5146, "2027-05-08", "Desktop"), (5148, "2027-02-27", "Mobile"), (5149, "2027-01-11", "Desktop"), (5149, "2027-05-06", "Mobile"), (5150, "2026-11-08", "Desktop"), (5150, "2026-12-16", "Mobile"), (5150, "2027-04-23", "Mobile"), (5152, "2027-01-15", "Mobile"), (5153, "2026-09-28", "Tablet"), (5153, "2026-11-16", "Desktop"), (5153, "2026-12-09", "Tablet"), (5153, "2027-03-14", "Tablet"), (5154, "2026-10-11", "Smart TV"), (5154, "2026-12-10", "Mobile"), (5154, "2026-12-10", "Smart TV"), (5154, "2026-12-24", "Tablet"), (5154, "2027-01-18", "Desktop"), (5154, "2027-01-27", "Desktop"), (5156, "2026-10-05", "Mobile"), (5156, "2026-10-12", "Desktop"), (5156, "2026-10-12", "Mobile"), (5156, "2026-12-24", "Mobile"), (5156, "2027-05-15", "Desktop"), (5156, "2027-05-22", "Desktop"), (5157, "2026-10-16", "Mobile"), (5158, "2026-09-29", "Desktop"), (5158, "2026-09-29", "Mobile"), (5159, "2027-02-12", "Tablet"), (5160, "2026-09-27", "Desktop"), (5160, "2026-10-16", "Smart TV"), (5160, "2026-11-05", "Tablet"), (5160, "2027-01-20", "Desktop"), (5160, "2027-03-09", "Desktop"), (5161, "2026-10-22", "Mobile"), (5161, "2026-10-22", "Smart TV"), (5161, "2026-10-28", "Mobile"), (5162, "2026-10-17", "Desktop"), (5162, "2026-12-26", "Mobile"), (5163, "2026-12-14", "Desktop"), (5164, "2027-04-07", "Smart TV"), (5165, "2027-01-24", "Desktop"), (5165, "2027-01-24", "Tablet"), (5165, "2027-02-27", "Smart TV"), (5165, "2027-03-30", "Desktop"), (5168, "2027-05-31", "Mobile"), (5169, "2027-03-15", "Mobile"), (5171, "2026-10-24", "Smart TV"), (5171, "2027-05-02", "Mobile"), (5172, "2027-01-31", "Mobile"), (5173, "2026-11-04", "Mobile"), (5173, "2026-11-21", "Desktop"), (5174, "2026-12-06", "Mobile"), (5174, "2027-01-21", "Mobile"), (5174, "2027-05-20", "Mobile"), (5175, "2027-02-28", "Desktop"), (5176, "2027-01-08", "Desktop"), (5176, "2027-02-04", "Desktop"), (5176, "2027-02-04", "Mobile"), (5176, "2027-05-21", "Mobile"), (5177, "2027-01-18", "Mobile"), (5177, "2027-03-25", "Mobile"), (5178, "2026-12-30", "Smart TV"), (5178, "2027-05-17", "Desktop"), (5179, "2026-12-29", "Tablet"), (5179, "2027-03-23", "Mobile"), (5179, "2027-04-05", "Mobile"), (5179, "2027-05-10", "Desktop"), (5179, "2027-05-17", "Tablet"), (5180, "2027-01-17", "Tablet"), (5180, "2027-01-22", "Desktop"), (5180, "2027-01-22", "Mobile"), (5181, "2026-12-06", "Desktop"), (5181, "2026-12-06", "Mobile"), (5181, "2027-01-22", "Smart TV"), (5181, "2027-02-07", "Mobile"), (5181, "2027-02-27", "Tablet"), (5184, "2027-03-31", "Desktop"), (5185, "2027-05-16", "Desktop"), (5186, "2027-01-21", "Mobile"), (5187, "2027-02-10", "Mobile"), (5187, "2027-03-14", "Mobile"), (5187, "2027-05-05", "Mobile"), (5187, "2027-05-16", "Desktop"), (5187, "2027-05-16", "Smart TV"), (5188, "2026-11-13", "Desktop"), (5188, "2026-12-31", "Mobile"), (5189, "2027-01-16", "Tablet"), (5189, "2027-04-02", "Desktop"), (5189, "2027-04-03", "Tablet"), (5189, "2027-05-20", "Desktop"), (5190, "2027-01-19", "Mobile"), (5190, "2027-02-16", "Desktop"), (5190, "2027-04-05", "Mobile"), (5192, "2027-01-13", "Tablet"), (5192, "2027-02-13", "Smart TV"), (5193, "2027-02-01", "Smart TV"), (5193, "2027-05-29", "Tablet"), (5194, "2027-01-29", "Smart TV"), (5194, "2027-04-05", "Desktop"), (5194, "2027-04-06", "Mobile"), (5194, "2027-05-01", "Mobile"), (5196, "2027-02-24", "Desktop"), (5196, "2027-03-01", "Tablet"), (5196, "2027-04-29", "Mobile"), (5196, "2027-05-18", "Desktop"), (5197, "2026-11-11", "Mobile"), (5197, "2027-04-09", "Tablet"), (5199, "2027-01-25", "Smart TV"), (5200, "2026-11-25", "Desktop"), (5200, "2026-11-25", "Mobile"), (5201, "2026-12-08", "Desktop"), (5201, "2027-03-08", "Mobile"), (5201, "2027-03-08", "Tablet"), (5201, "2027-03-30", "Desktop"), (5201, "2027-04-17", "Mobile"), (5201, "2027-04-17", "Tablet"), (5201, "2027-05-04", "Tablet"), (5202, "2027-03-04", "Desktop"), (5204, "2027-02-19", "Tablet"), (5205, "2026-12-25", "Desktop"), (5205, "2027-01-24", "Desktop"), (5205, "2027-02-04", "Mobile"), (5205, "2027-02-04", "Smart TV"), (5205, "2027-03-03", "Desktop"), (5205, "2027-04-29", "Mobile"), (5206, "2026-12-20", "Mobile"), (5207, "2026-12-28", "Tablet"), (5207, "2027-01-11", "Mobile"), (5209, "2027-03-03", "Tablet"), (5211, "2027-04-14", "Mobile"), (5213, "2027-04-15", "Desktop"), (5213, "2027-04-15", "Mobile"), (5214, "2027-01-05", "Mobile"), (5214, "2027-01-10", "Desktop"), (5214, "2027-01-16", "Mobile"), (5214, "2027-04-18", "Mobile"), (5216, "2027-02-12", "Tablet"), (5218, "2027-01-29", "Smart TV"), (5218, "2027-02-11", "Mobile"), (5218, "2027-04-03", "Smart TV"), (5218, "2027-05-14", "Mobile"), (5220, "2026-12-23", "Smart TV"), (5220, "2027-02-15", "Tablet"), (5220, "2027-02-23", "Mobile"), (5220, "2027-04-06", "Tablet"), (5221, "2026-12-08", "Mobile"), (5221, "2026-12-13", "Desktop"), (5221, "2026-12-13", "Smart TV"), (5221, "2027-01-26", "Desktop"), (5221, "2027-02-24", "Desktop"), (5221, "2027-02-24", "Tablet"), (5222, "2026-12-23", "Tablet"), (5222, "2027-03-27", "Smart TV"), (5222, "2027-05-17", "Desktop"), (5223, "2026-12-29", "Tablet"), (5223, "2027-05-20", "Desktop"), (5223, "2027-05-20", "Mobile"), (5225, "2027-03-12", "Mobile"), (5225, "2027-05-25", "Mobile"), (5226, "2026-12-16", "Mobile"), (5226, "2026-12-23", "Smart TV"), (5226, "2027-01-14", "Mobile"), (5226, "2027-04-10", "Mobile"), (5226, "2027-04-28", "Mobile"), (5227, "2027-01-05", "Tablet"), (5227, "2027-02-03", "Desktop"), (5228, "2027-02-20", "Smart TV"), (5228, "2027-04-19", "Tablet"), (5229, "2027-01-07", "Mobile"), (5229, "2027-02-03", "Tablet"), (5229, "2027-02-22", "Desktop"), (5229, "2027-05-05", "Mobile"), (5230, "2026-12-30", "Tablet"), (5230, "2027-01-11", "Desktop"), (5230, "2027-03-03", "Desktop"), (5230, "2027-03-03", "Mobile"), (5230, "2027-05-29", "Mobile"), (5232, "2027-01-03", "Mobile"), (5233, "2027-02-16", "Mobile"), (5233, "2027-02-26", "Mobile"), (5233, "2027-03-12", "Tablet"), (5233, "2027-05-27", "Smart TV"), (5234, "2027-01-11", "Mobile"), (5234, "2027-01-24", "Desktop"), (5234, "2027-03-01", "Desktop"), (5234, "2027-03-01", "Mobile"), (5234, "2027-05-12", "Smart TV"), (5236, "2026-12-30", "Tablet"), (5237, "2027-01-08", "Tablet"), (5238, "2027-02-21", "Mobile"), (5238, "2027-02-21", "Smart TV"), (5239, "2027-01-23", "Tablet"), (5239, "2027-04-11", "Mobile"), (5239, "2027-04-16", "Desktop"), (5239, "2027-04-16", "Mobile"), (5240, "2027-03-18", "Mobile"), (5240, "2027-03-18", "Smart TV"), (5241, "2027-01-23", "Desktop"), (5241, "2027-04-24", "Mobile"), (5242, "2027-01-13", "Mobile"), (5242, "2027-01-13", "Smart TV"), (5244, "2027-01-09", "Desktop"), (5244, "2027-03-31", "Desktop"), (5244, "2027-04-29", "Desktop"), (5244, "2027-05-05", "Desktop"), (5245, "2027-01-21", "Smart TV"), (5246, "2027-04-23", "Desktop"), (5248, "2027-01-14", "Desktop"), (5248, "2027-02-05", "Mobile"), (5248, "2027-03-24", "Mobile"), (5248, "2027-05-14", "Smart TV"), (5249, "2027-05-17", "Tablet"), (5251, "2027-03-03", "Desktop"), (5251, "2027-05-10", "Mobile"), (5252, "2027-02-23", "Desktop"), (5252, "2027-03-11", "Tablet"), (5252, "2027-03-21", "Mobile"), (5252, "2027-04-19", "Desktop"), (5252, "2027-04-19", "Smart TV"), (5254, "2027-02-19", "Mobile"), (5254, "2027-02-24", "Mobile"), (5254, "2027-04-05", "Smart TV"), (5255, "2027-04-20", "Mobile"), (5255, "2027-04-20", "Smart TV"), (5257, "2027-01-21", "Mobile"), (5257, "2027-04-05", "Mobile"), (5257, "2027-05-14", "Mobile"), (5258, "2027-03-07", "Tablet"), (5258, "2027-04-29", "Smart TV"), (5259, "2027-02-26", "Mobile"), (5259, "2027-05-21", "Mobile"), (5260, "2027-02-19", "Desktop"), (5260, "2027-02-19", "Mobile"), (5260, "2027-03-08", "Mobile"), (5260, "2027-03-08", "Tablet"), (5261, "2027-03-18", "Desktop"), (5261, "2027-04-01", "Tablet"), (5261, "2027-04-20", "Mobile"), (5262, "2027-02-02", "Mobile"), (5262, "2027-02-11", "Tablet"), (5262, "2027-03-14", "Mobile"), (5262, "2027-04-27", "Tablet"), (5262, "2027-04-30", "Smart TV"), (5264, "2027-02-26", "Desktop"), (5264, "2027-02-26", "Mobile"), (5264, "2027-02-28", "Mobile"), (5264, "2027-03-16", "Tablet"), (5264, "2027-04-19", "Mobile"), (5265, "2027-05-27", "Mobile"), (5266, "2027-02-14", "Mobile"), (5267, "2027-02-11", "Desktop"), (5267, "2027-03-07", "Mobile"), (5267, "2027-04-10", "Mobile"), (5270, "2027-03-26", "Mobile"), (5270, "2027-03-26", "Tablet"), (5270, "2027-04-09", "Smart TV"), (5270, "2027-04-25", "Mobile"), (5270, "2027-05-08", "Tablet"), (5271, "2027-03-05", "Smart TV"), (5271, "2027-03-27", "Desktop"), (5271, "2027-04-10", "Desktop"), (5271, "2027-04-10", "Mobile"), (5272, "2027-03-28", "Mobile"), (5273, "2027-05-15", "Mobile"), (5274, "2027-03-01", "Desktop"), (5274, "2027-04-28", "Mobile"), (5274, "2027-05-23", "Mobile"), (5276, "2027-02-23", "Mobile"), (5276, "2027-03-12", "Mobile"), (5276, "2027-03-13", "Mobile"), (5276, "2027-04-12", "Desktop"), (5276, "2027-05-01", "Desktop"), (5276, "2027-05-01", "Mobile"), (5277, "2027-05-23", "Mobile"), (5277, "2027-05-31", "Desktop"), (5279, "2027-03-19", "Mobile"), (5279, "2027-03-23", "Mobile"), (5279, "2027-03-23", "Tablet"), (5279, "2027-04-07", "Mobile"), (5280, "2027-02-18", "Mobile"), (5280, "2027-04-02", "Desktop"), (5280, "2027-04-02", "Mobile"), (5280, "2027-04-08", "Mobile"), (5280, "2027-04-20", "Tablet"), (5280, "2027-04-23", "Desktop"), (5280, "2027-04-23", "Tablet"), (5281, "2027-05-20", "Mobile"), (5281, "2027-05-21", "Desktop"), (5281, "2027-05-21", "Tablet"), (5282, "2027-02-22", "Desktop"), (5282, "2027-02-23", "Tablet"), (5283, "2027-03-04", "Tablet"), (5284, "2027-05-12", "Mobile"), (5285, "2027-03-01", "Smart TV"), (5285, "2027-05-23", "Tablet"), (5286, "2027-03-31", "Mobile"), (5286, "2027-04-15", "Mobile"), (5286, "2027-04-20", "Mobile"), (5286, "2027-04-22", "Mobile"), (5288, "2027-04-04", "Mobile"), (5288, "2027-04-05", "Mobile"), (5288, "2027-04-23", "Desktop"), (5288, "2027-05-14", "Mobile"), (5288, "2027-05-19", "Mobile"), (5290, "2027-04-23", "Tablet"), (5290, "2027-05-15", "Mobile"), (5291, "2027-03-18", "Desktop"), (5291, "2027-03-18", "Tablet"), (5291, "2027-03-25", "Desktop"), (5291, "2027-04-06", "Mobile"), (5291, "2027-05-04", "Mobile"), (5291, "2027-05-14", "Mobile"), (5292, "2027-03-27", "Desktop"), (5292, "2027-05-06", "Mobile"), (5293, "2027-03-08", "Mobile"), (5293, "2027-03-08", "Tablet"), (5293, "2027-04-06", "Smart TV"), (5293, "2027-04-13", "Mobile"), (5293, "2027-04-27", "Mobile"), (5294, "2027-03-11", "Desktop"), (5294, "2027-03-11", "Mobile"), (5294, "2027-04-11", "Desktop"), (5294, "2027-04-17", "Mobile"), (5295, "2027-04-23", "Mobile"), (5296, "2027-04-02", "Smart TV"), (5296, "2027-05-06", "Tablet"), (5297, "2027-03-10", "Desktop"), (5297, "2027-03-16", "Mobile"), (5297, "2027-03-17", "Mobile"), (5297, "2027-03-18", "Mobile"), (5297, "2027-05-01", "Smart TV"), (5298, "2027-04-11", "Mobile"), (5298, "2027-05-29", "Desktop"), (5298, "2027-05-29", "Mobile"), (5299, "2027-04-02", "Tablet"), (5299, "2027-05-29", "Desktop"), (5299, "2027-05-31", "Desktop"), (5300, "2027-03-22", "Desktop"), (5300, "2027-04-13", "Desktop"), (5300, "2027-04-20", "Tablet"), (5301, "2027-03-25", "Mobile"), (5301, "2027-04-23", "Mobile"), (5301, "2027-05-05", "Desktop"), (5301, "2027-05-19", "Mobile"), (5302, "2027-05-02", "Desktop"), (5303, "2027-04-03", "Mobile"), (5303, "2027-04-27", "Mobile"), (5304, "2027-03-21", "Mobile"), (5304, "2027-04-14", "Desktop"), (5304, "2027-04-20", "Mobile"), (5304, "2027-05-10", "Mobile"), (5305, "2027-04-04", "Mobile"), (5305, "2027-04-28", "Smart TV"), (5305, "2027-05-28", "Desktop"), (5305, "2027-05-28", "Mobile"), (5306, "2027-05-08", "Tablet"), (5306, "2027-05-15", "Desktop"), (5307, "2027-03-23", "Tablet"), (5308, "2027-05-16", "Smart TV"), (5309, "2027-03-30", "Mobile"), (5309, "2027-04-26", "Tablet"), (5309, "2027-05-04", "Tablet"), (5309, "2027-05-18", "Desktop"), (5309, "2027-05-18", "Mobile"), (5311, "2027-04-09", "Mobile"), (5311, "2027-05-13", "Desktop"), (5311, "2027-05-21", "Mobile"), (5312, "2027-03-30", "Smart TV"), (5312, "2027-04-21", "Mobile"), (5312, "2027-05-02", "Mobile"), (5312, "2027-05-11", "Tablet"), (5312, "2027-06-01", "Mobile"), (5314, "2027-05-01", "Desktop"), (5314, "2027-06-01", "Desktop"), (5315, "2027-05-25", "Mobile"), (5315, "2027-05-27", "Mobile"), (5316, "2027-04-21", "Mobile"), (5316, "2027-05-21", "Tablet"), (5317, "2027-04-29", "Desktop"), (5317, "2027-05-13", "Desktop"), (5317, "2027-05-17", "Mobile"), (5317, "2027-05-20", "Tablet"), (5318, "2027-05-02", "Tablet"), (5318, "2027-05-05", "Desktop"), (5320, "2027-05-13", "Mobile"), (5320, "2027-05-13", "Tablet"), (5321, "2027-05-10", "Desktop"), (5321, "2027-05-10", "Tablet"), (5322, "2027-04-28", "Mobile"), (5322, "2027-05-01", "Tablet"), (5322, "2027-05-09", "Desktop"), (5322, "2027-05-23", "Mobile"), (5323, "2027-04-18", "Desktop"), (5323, "2027-04-18", "Smart TV"), (5323, "2027-05-08", "Mobile"), (5324, "2027-04-19", "Desktop"), (5325, "2027-04-25", "Tablet"), (5325, "2027-05-08", "Smart TV"), (5326, "2027-04-26", "Mobile"), (5326, "2027-05-13", "Mobile"), (5328, "2027-05-16", "Mobile"), (5328, "2027-05-17", "Mobile"), (5328, "2027-05-21", "Mobile"), (5329, "2027-05-13", "Desktop"), (5330, "2027-04-27", "Mobile"), (5330, "2027-05-02", "Smart TV"), (5330, "2027-05-03", "Desktop"), (5330, "2027-05-09", "Tablet"), (5331, "2027-04-24", "Mobile"), (5331, "2027-05-08", "Desktop"), (5331, "2027-05-10", "Desktop"), (5331, "2027-05-10", "Mobile"), (5333, "2027-05-02", "Mobile"), (5333, "2027-05-16", "Tablet"), (5333, "2027-05-18", "Mobile"), (5334, "2027-05-08", "Smart TV"), (5334, "2027-05-14", "Mobile"), (5334, "2027-05-27", "Mobile"), (5335, "2027-05-21", "Desktop"), (5335, "2027-05-30", "Mobile"), (5337, "2027-04-29", "Desktop"), (5337, "2027-05-01", "Mobile"), (5338, "2027-05-08", "Mobile"), (5338, "2027-05-09", "Smart TV"), (5338, "2027-05-19", "Mobile")')

    # cur.execute('INSERT INTO user_activity (user_id, login_date, device_category) VALUES (5068, "2027-01-14", "Desktop"), (5068, "2027-02-09", "Tablet"), (5070, "2027-03-07", "Mobile"), (5072, "2027-02-13", "Desktop"), (5073, "2027-03-30", "Desktop"), (5073, "2027-03-30", "Tablet"), (5076, "2027-05-22", "Tablet"), (5077, "2027-02-19", "Mobile"), (5077, "2027-02-19", "Tablet"), (5079, "2027-01-11", "Mobile"), (5080, "2026-08-18", "Tablet"), (5080, "2026-09-27", "Desktop"), (5081, "2027-02-24", "Tablet"), (5081, "2027-03-24", "Mobile"), (5082, "2026-11-22", "Desktop"), (5082, "2027-01-04", "Mobile"), (5082, "2027-03-05", "Tablet"), (5083, "2026-08-22", "Desktop"), (5083, "2027-03-02", "Mobile"), (5084, "2026-12-12", "Desktop"), (5084, "2027-02-12", "Mobile"), (5084, "2027-02-12", "Smart TV"), (5086, "2026-09-29", "Tablet"), (5086, "2027-02-11", "Desktop"), (5086, "2027-02-27", "Desktop"), (5087, "2027-01-28", "Mobile"), (5088, "2026-11-20", "Mobile"), (5088, "2027-01-24", "Mobile"), (5089, "2026-07-02", "Tablet"), (5089, "2026-08-17", "Mobile"), (5089, "2026-10-26", "Smart TV"), (5091, "2027-04-11", "Desktop"), (5093, "2026-08-02", "Desktop"), (5095, "2026-07-13", "Desktop"), (5095, "2026-08-04", "Smart TV"), (5096, "2026-12-16", "Mobile"), (5096, "2027-03-01", "Smart TV"), (5096, "2027-05-15", "Mobile"), (5097, "2026-09-08", "Mobile"), (5097, "2026-11-29", "Mobile"), (5097, "2026-12-24", "Mobile"), (5104, "2026-11-29", "Tablet"), (5104, "2027-04-06", "Desktop"), (5105, "2027-01-17", "Mobile"), (5105, "2027-02-06", "Mobile"), (5106, "2027-03-18", "Mobile"), (5106, "2027-05-12", "Desktop"), (5108, "2026-09-03", "Desktop"), (5108, "2027-02-16", "Tablet"), (5108, "2027-04-15", "Mobile"), (5110, "2027-04-13", "Mobile"), (5111, "2026-10-30", "Mobile"), (5112, "2026-07-31", "Desktop"), (5117, "2026-09-07", "Mobile"), (5119, "2027-03-12", "Mobile"), (5120, "2027-03-02", "Mobile"), (5122, "2026-10-20", "Smart TV"), (5122, "2026-12-22", "Mobile"), (5122, "2027-05-13", "Mobile"), (5123, "2026-09-25", "Tablet"), (5123, "2027-04-18", "Mobile"), (5124, "2027-03-02", "Desktop"), (5125, "2027-01-31", "Desktop"), (5125, "2027-04-11", "Smart TV"), (5125, "2027-04-15", "Tablet"), (5127, "2026-11-09", "Desktop"), (5127, "2027-01-19", "Mobile"), (5127, "2027-04-08", "Smart TV"), (5128, "2027-01-24", "Mobile"), (5128, "2027-02-06", "Mobile"), (5129, "2027-01-03", "Desktop"), (5130, "2027-05-05", "Mobile"), (5132, "2027-03-04", "Tablet"), (5133, "2027-02-22", "Desktop"), (5133, "2027-03-08", "Mobile"), (5133, "2027-05-23", "Desktop"), (5134, "2026-11-20", "Mobile"), (5137, "2026-09-08", "Tablet"), (5137, "2026-11-16", "Desktop"), (5137, "2027-01-03", "Mobile"), (5139, "2026-10-27", "Desktop"), (5139, "2026-12-15", "Tablet"), (5142, "2026-11-10", "Mobile"), (5142, "2027-05-08", "Desktop"), (5144, "2027-01-23", "Desktop"), (5146, "2026-11-22", "Mobile"), (5149, "2027-05-06", "Mobile"), (5150, "2027-04-23", "Mobile"), (5152, "2027-01-15", "Mobile"), (5153, "2026-09-28", "Tablet"), (5153, "2026-11-16", "Desktop"), (5153, "2026-12-09", "Tablet"), (5154, "2026-12-10", "Mobile"), (5154, "2026-12-10", "Smart TV"), (5154, "2026-12-24", "Tablet"), (5156, "2026-10-05", "Mobile"), (5156, "2026-12-24", "Mobile"), (5156, "2027-05-15", "Desktop"), (5157, "2026-10-16", "Mobile"), (5158, "2026-09-29", "Desktop"), (5159, "2027-02-12", "Tablet"), (5160, "2026-11-05", "Tablet"), (5162, "2026-12-26", "Mobile"), (5165, "2027-01-24", "Desktop"), (5165, "2027-01-24", "Tablet"), (5165, "2027-02-27", "Smart TV"), (5168, "2027-05-31", "Mobile"), (5169, "2027-03-15", "Mobile"), (5171, "2026-10-24", "Smart TV"), (5173, "2026-11-04", "Mobile"), (5174, "2026-12-06", "Mobile"), (5174, "2027-05-20", "Mobile"), (5176, "2027-02-04", "Desktop"), (5177, "2027-01-18", "Mobile"), (5177, "2027-03-25", "Mobile"), (5179, "2026-12-29", "Tablet"), (5179, "2027-03-23", "Mobile"), (5179, "2027-05-10", "Desktop"), (5179, "2027-05-17", "Tablet"), (5180, "2027-01-17", "Tablet"), (5180, "2027-01-22", "Desktop"), (5181, "2027-02-07", "Mobile"), (5184, "2027-03-31", "Desktop"), (5185, "2027-05-16", "Desktop"), (5186, "2027-01-21", "Mobile"), (5187, "2027-02-10", "Mobile"), (5187, "2027-03-14", "Mobile"), (5187, "2027-05-16", "Desktop"), (5188, "2026-12-31", "Mobile"), (5192, "2027-02-13", "Smart TV"), (5196, "2027-02-24", "Desktop"), (5199, "2027-01-25", "Smart TV"), (5200, "2026-11-25", "Desktop"), (5200, "2026-11-25", "Mobile"), (5201, "2027-03-08", "Mobile"), (5201, "2027-04-17", "Mobile"), (5202, "2027-03-04", "Desktop"), (5205, "2026-12-25", "Desktop"), (5205, "2027-02-04", "Mobile"), (5205, "2027-04-29", "Mobile"), (5207, "2026-12-28", "Tablet"), (5214, "2027-01-05", "Mobile"), (5214, "2027-01-10", "Desktop"), (5218, "2027-02-11", "Mobile"), (5218, "2027-04-03", "Smart TV"), (5218, "2027-05-14", "Mobile"), (5220, "2027-02-15", "Tablet"), (5221, "2026-12-08", "Mobile"), (5221, "2027-01-26", "Desktop"), (5222, "2026-12-23", "Tablet"), (5222, "2027-05-17", "Desktop"), (5223, "2027-05-20", "Desktop"), (5223, "2027-05-20", "Mobile"), (5225, "2027-03-12", "Mobile"), (5225, "2027-05-25", "Mobile"), (5226, "2026-12-16", "Mobile"), (5226, "2026-12-23", "Smart TV"), (5228, "2027-02-20", "Smart TV"), (5229, "2027-01-07", "Mobile"), (5229, "2027-02-22", "Desktop"), (5229, "2027-05-05", "Mobile"), (5230, "2027-03-03", "Mobile"), (5232, "2027-01-03", "Mobile"), (5233, "2027-02-16", "Mobile"), (5233, "2027-03-12", "Tablet"), (5234, "2027-01-24", "Desktop"), (5234, "2027-03-01", "Mobile"), (5237, "2027-01-08", "Tablet"), (5238, "2027-02-21", "Mobile"), (5238, "2027-02-21", "Smart TV"), (5239, "2027-04-16", "Desktop"), (5239, "2027-04-16", "Mobile"), (5240, "2027-03-18", "Mobile"), (5241, "2027-04-24", "Mobile"), (5242, "2027-01-13", "Smart TV"), (5244, "2027-01-09", "Desktop"), (5244, "2027-03-31", "Desktop"), (5244, "2027-04-29", "Desktop"), (5244, "2027-05-05", "Desktop"), (5245, "2027-01-21", "Smart TV"), (5248, "2027-01-14", "Desktop"), (5248, "2027-02-05", "Mobile"), (5248, "2027-05-14", "Smart TV"), (5251, "2027-03-03", "Desktop"), (5251, "2027-05-10", "Mobile"), (5252, "2027-03-21", "Mobile"), (5252, "2027-04-19", "Smart TV"), (5254, "2027-04-05", "Smart TV"), (5257, "2027-01-21", "Mobile"), (5258, "2027-03-07", "Tablet"), (5259, "2027-05-21", "Mobile"), (5260, "2027-02-19", "Mobile"), (5261, "2027-03-18", "Desktop"), (5262, "2027-02-02", "Mobile"), (5262, "2027-04-27", "Tablet"), (5262, "2027-04-30", "Smart TV"), (5267, "2027-02-11", "Desktop"), (5270, "2027-04-09", "Smart TV"), (5270, "2027-04-25", "Mobile"), (5270, "2027-05-08", "Tablet"), (5271, "2027-03-05", "Smart TV"), (5273, "2027-05-15", "Mobile"), (5276, "2027-04-12", "Desktop"), (5276, "2027-05-01", "Desktop"), (5276, "2027-05-01", "Mobile"), (5277, "2027-05-31", "Desktop"), (5279, "2027-04-07", "Mobile"), (5281, "2027-05-21", "Desktop"), (5284, "2027-05-12", "Mobile"), (5285, "2027-05-23", "Tablet"), (5286, "2027-03-31", "Mobile"), (5286, "2027-04-15", "Mobile"), (5286, "2027-04-20", "Mobile"), (5286, "2027-04-22", "Mobile"), (5288, "2027-04-04", "Mobile"), (5288, "2027-05-14", "Mobile"), (5290, "2027-05-15", "Mobile"), (5291, "2027-03-18", "Desktop"), (5291, "2027-03-18", "Tablet"), (5291, "2027-03-25", "Desktop"), (5291, "2027-04-06", "Mobile"), (5293, "2027-04-06", "Smart TV"), (5294, "2027-03-11", "Desktop"), (5294, "2027-04-11", "Desktop"), (5294, "2027-04-17", "Mobile"), (5295, "2027-04-23", "Mobile"), (5296, "2027-04-02", "Smart TV"), (5297, "2027-05-01", "Smart TV"), (5299, "2027-05-29", "Desktop"), (5299, "2027-05-31", "Desktop"), (5300, "2027-04-20", "Tablet"), (5301, "2027-03-25", "Mobile"), (5302, "2027-05-02", "Desktop"), (5303, "2027-04-03", "Mobile"), (5304, "2027-05-10", "Mobile"), (5305, "2027-04-04", "Mobile"), (5306, "2027-05-15", "Desktop"), (5309, "2027-03-30", "Mobile"), (5309, "2027-04-26", "Tablet"), (5309, "2027-05-04", "Tablet"), (5309, "2027-05-18", "Desktop"), (5309, "2027-05-18", "Mobile"), (5312, "2027-03-30", "Smart TV"), (5312, "2027-05-02", "Mobile"), (5312, "2027-05-11", "Tablet"), (5314, "2027-06-01", "Desktop"), (5315, "2027-05-27", "Mobile"), (5317, "2027-04-29", "Desktop"), (5317, "2027-05-20", "Tablet"), (5320, "2027-05-13", "Mobile"), (5321, "2027-05-10", "Desktop"), (5322, "2027-05-01", "Tablet"), (5322, "2027-05-23", "Mobile"), (5323, "2027-04-18", "Smart TV"), (5324, "2027-04-19", "Desktop"), (5325, "2027-05-08", "Smart TV"), (5326, "2027-04-26", "Mobile"), (5328, "2027-05-16", "Mobile"), (5329, "2027-05-13", "Desktop"), (5330, "2027-05-03", "Desktop"), (5331, "2027-04-24", "Mobile"), (5331, "2027-05-08", "Desktop"), (5331, "2027-05-10", "Desktop"), (5334, "2027-05-14", "Mobile"), (5334, "2027-05-27", "Mobile"), (5335, "2027-05-21", "Desktop"), (5335, "2027-05-30", "Mobile"), (5337, "2027-04-29", "Desktop"), (5337, "2027-05-01", "Mobile"), (5338, "2027-05-19", "Tablet"), (5338, "2027-05-26", "Mobile"), (5339, "2027-05-09", "Desktop"), (5340, "2027-05-09", "Tablet"), (5341, "2027-06-01", "Desktop"), (5342, "2027-06-01", "Desktop"), (5342, "2027-06-01", "Mobile"), (5344, "2027-05-19", "Desktop"), (5345, "2027-05-14", "Desktop"), (5345, "2027-05-31", "Mobile"), (5346, "2027-05-18", "Desktop"), (5347, "2027-05-23", "Mobile"), (5348, "2027-05-16", "Mobile"), (5348, "2027-05-20", "Mobile"), (5348, "2027-05-21", "Mobile"), (5348, "2027-05-26", "Mobile"), (5349, "2027-05-17", "Smart TV"), (5351, "2027-05-24", "Tablet"), (5353, "2027-05-22", "Desktop"), (5353, "2027-05-24", "Mobile"), (5355, "2027-05-23", "Desktop"), (5355, "2027-05-27", "Mobile"), (5355, "2027-05-28", "Desktop"), (5359, "2027-05-26", "Mobile"), (5359, "2027-05-26", "Tablet"), (5360, "2027-05-25", "Mobile"), (5360, "2027-05-28", "Mobile"), (5364, "2027-05-31", "Tablet"), (5365, "2027-05-30", "Mobile"), (5365, "2027-05-31", "Desktop"), (5365, "2027-06-01", "Desktop")')



    # --- revenue last 7 dates ---
    cur.execute('SELECT total_price, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    # total revenue for last 7 dates
    total_revenue_7 = [0,0,0,0,0,0,0]

    data = pd.DataFrame.from_dict(rows)

    for i in range(len(total_revenue_7)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                total_revenue_7[i] += data[0][j]

    # total revenue
    total_revenue1 = 0

    for i in range(len(total_revenue_7)):
        total_revenue1 += total_revenue_7[i]

    # --- total revenue for last 7 dates comparison ---
    cur.execute('SELECT total_price, purchase_date FROM purchases')

    rows = cur.fetchall()

    total_revenue_7_comparison = [0,0,0,0,0,0,0]

    data = pd.DataFrame.from_dict(rows)

    for i in range(len(total_revenue_7_comparison)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_7_days_ago[i]):
                total_revenue_7_comparison[i] += data[0][j]

    # total revenue
    total_revenue1_comparison = 0

    for i in range(len(total_revenue_7_comparison)):
        total_revenue1_comparison += total_revenue_7_comparison[i]

    # --- revenue last 30 dates ---
    cur.execute('SELECT total_price, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_30_dates[0], last_30_dates[-1]))

    rows = cur.fetchall()

    # total revenue for last 30 dates
    total_revenue_30 = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

    data = pd.DataFrame.from_dict(rows)

    for i in range(len(total_revenue_30)):
        for j in range(len(data)):
            if (data[1][j] == last_30_dates[i]):
                total_revenue_30[i] += data[0][j]

    # total revenue
    total_revenue2 = 0

    for i in range(len(total_revenue_30)):
        total_revenue2 += total_revenue_30[i]

    # --- revenue last 30 dates comparison ---
    cur.execute('SELECT total_price, purchase_date FROM purchases')

    rows = cur.fetchall()

    total_revenue_30_comparison = [0] * 30

    data = pd.DataFrame.from_dict(rows)

    for i in range(len(total_revenue_30_comparison)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_30_days_ago[i]):
                total_revenue_30_comparison[i] += data[0][j]

    # total revenue
    total_revenue2_comparison = 0

    for i in range(len(total_revenue_30_comparison)):
        total_revenue2_comparison += total_revenue_30_comparison[i]

    # --- revenue last 60 dates ---
    cur.execute('SELECT total_price, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_60_dates[0], last_60_dates[-1]))

    rows = cur.fetchall()

    # total revenue for last 60 dates
    total_revenue_60 = [0] * 60

    data = pd.DataFrame.from_dict(rows)

    for i in range(len(total_revenue_60)):
        for j in range(len(data)):
            if (data[1][j] == last_60_dates[i]):
                total_revenue_60[i] += data[0][j]

    # total revenue
    total_revenue3 = 0

    for i in range(len(total_revenue_60)):
        total_revenue3 += total_revenue_60[i]

    # --- revenue last 60 dates comparison ---
    cur.execute('SELECT total_price, purchase_date FROM purchases')

    rows = cur.fetchall()

    # total revenue for last 60 dates
    total_revenue_60_comparison = [0] * 60

    data = pd.DataFrame.from_dict(rows)

    for i in range(len(total_revenue_60_comparison)):
        for j in range(len(data)):
            if (data[1][j] == dates_ending_60_days_ago[i]):
                total_revenue_60_comparison[i] += data[0][j]

    # total revenue
    total_revenue3_comparison = 0

    for i in range(len(total_revenue_60_comparison)):
        total_revenue3_comparison += total_revenue_60_comparison[i]

    # --- total purchasers for last 7 days ---
    total_purchasers_7 = [0] * 7

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers_7)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                total_purchasers_7[i] = total_purchasers_7[i] + 1

    total_purchasers1= 0
        
    for i in range(len(total_purchasers_7)):
        total_purchasers1 += total_purchasers_7[i]

    # --- total purchasers for last 7 days compare ---
    total_purchasers_7_compare = [0] * 7

    cur.execute('SELECT user_id, purchase_date FROM purchases')

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers_7_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_7_days_ago[i]):
                total_purchasers_7_compare[i] = total_purchasers_7_compare[i] + 1

    total_purchasers1_compare = 0
        
    for i in range(len(total_purchasers_7_compare)):
        total_purchasers1_compare += total_purchasers_7_compare[i]

    # --- total purchasers for last 30 days ---
    total_purchasers_30 = [0] * 30

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_30_dates[0], last_30_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers_30)):
        for j in range(len(data)):
            if (data[1][j] == last_30_dates[i]):
                total_purchasers_30[i] = total_purchasers_30[i] + 1

    total_purchasers2 = 0
        
    for i in range(len(total_purchasers_30)):
        total_purchasers2 += total_purchasers_30[i]

    # --- total purchasers for last 30 days compare ---
    total_purchasers_30_compare = [0] * 30

    cur.execute('SELECT user_id, purchase_date FROM purchases')

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers_30_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_30_days_ago[i]):
                total_purchasers_30_compare[i] = total_purchasers_30_compare[i] + 1

    total_purchasers2_compare = 0
        
    for i in range(len(total_purchasers_30_compare)):
        total_purchasers2_compare += total_purchasers_30_compare[i]

    # --- total purchasers for last 60 days ---
    total_purchasers_60 = [0] * 60

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_60_dates[0], last_60_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers_60)):
        for j in range(len(data)):
            if (data[1][j] == last_60_dates[i]):
                total_purchasers_60[i] = total_purchasers_60[i] + 1

    total_purchasers3= 0
        
    for i in range(len(total_purchasers_60)):
        total_purchasers3 += total_purchasers_60[i]

    # --- total purchasers for last 60 days compare ---
    total_purchasers_60_compare = [0] * 60

    cur.execute('SELECT user_id, purchase_date FROM purchases')

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers_60_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_ending_60_days_ago[i]):
                total_purchasers_60_compare[i] = total_purchasers_60_compare[i] + 1

    total_purchasers3_compare = 0
        
    for i in range(len(total_purchasers_60_compare)):
        total_purchasers3_compare += total_purchasers_60_compare[i]

    # --- first time purchasers for each date last 7 days ---
    first_purchasers7 = [0] * 7

    # get id of all first time purchasers
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(first_purchasers7)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                first_purchasers7[i] = first_purchasers7[i] + 1

    first_purchasers1 = 0

    for i in range(len(first_purchasers7)):
        first_purchasers1 += first_purchasers7[i]

    # --- first time purchasers for each date last 7 days compare ---
    first_purchasers7_compare = [0] * 7

    # get id of all first time purchasers
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases GROUP BY user_id HAVING COUNT(user_id) > 1)')

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(first_purchasers7_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_7_days_ago[i]):
                first_purchasers7_compare[i] = first_purchasers7_compare[i] + 1

    first_purchasers1_compare = 0

    for i in range(len(first_purchasers7_compare)):
        first_purchasers1_compare += first_purchasers7_compare[i]

    # --- first time purchasers for each date last 30 days ---
    first_purchasers30 = [0] * 30

    # get id of all first time purchasers
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (last_30_dates[0], last_30_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(first_purchasers30)):
        for j in range(len(data)):
            if (data[1][j] == last_30_dates[i]):
                first_purchasers30[i] = first_purchasers30[i] + 1

    first_purchasers2 = 0

    for i in range(len(first_purchasers30)):
        first_purchasers2 += first_purchasers30[i]

    # --- first time purchasers for each date last 30 days compare ---
    first_purchasers30_compare = [0] * 30

    # get id of all first time purchasers
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases GROUP BY user_id HAVING COUNT(user_id) > 1)')

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(first_purchasers30_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_30_days_ago[i]):
                first_purchasers30_compare[i] = first_purchasers30_compare[i] + 1

    first_purchasers2_compare = 0

    for i in range(len(first_purchasers30_compare)):
        first_purchasers2_compare += first_purchasers30_compare[i]

    # first time purchasers for each date last 60 days
    first_purchasers60 = [0] * 60

    # get id of all first time purchasers
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (last_60_dates[0], last_60_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(first_purchasers60)):
        for j in range(len(data)):
            if (data[1][j] == last_60_dates[i]):
                first_purchasers60[i] = first_purchasers60[i] + 1

    first_purchasers3 = 0

    for i in range(len(first_purchasers60)):
        first_purchasers3 += first_purchasers60[i]

    # --- first time purchasers for each date last 60 days compare ---
    first_purchasers60_compare = [0] * 60

    # get id of all first time purchasers
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases GROUP BY user_id HAVING COUNT(user_id) > 1)')

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(first_purchasers60_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_ending_60_days_ago[i]):
                first_purchasers60_compare[i] = first_purchasers60_compare[i] + 1

    first_purchasers3_compare = 0

    for i in range(len(first_purchasers60_compare)):
        first_purchasers3_compare += first_purchasers60_compare[i]

    # --- average purchase revenue per date last 7 days ---

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    # fetch data
    rows = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases = data

    # number of users
    total_users_7 = [0] * 7

    # get number of purchasers for everyday
    for i in range(len(total_users_7)):
        for j in range(len(unique_user_purchases)):
            if (unique_user_purchases[1][j] == last_7_dates[i]):
                total_users_7[i] = total_users_7[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day_7 = [0,0,0,0,0,0,0]

    # get total for everyday
    for i in range(len(total_day_7)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                total_day_7[i] += round(data[2][j], 2)

    # round numbers
    for i in range(len(total_day_7)):
        total_day_7[i] = round(total_day_7[i], 2)

    # get average
    average_7 = [0] * 7

    for i in range(len(average_7)):
        if (total_users_7[i] != 0):
            average_7[i] = total_day_7[i] / total_users_7[i]

    # total average

    # total number of users
    total_users_number_7 = 0

    for i in range(len(total_users_7)):
        total_users_number_7 += total_users_7[i]

    # total number
    total = 0

    for i in range(len(total_day_7)):
        total += total_day_7[i]

    # get average
    average_total_7 = 0

    if (total_users_number_7 != 0):
        average_total_7 = total / total_users_number_7

    # --- average purchase revenue per date last 7 days compare ---

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases')

    # fetch data
    rows = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases = data

    # number of users
    total_users_7_compare_average = [0] * 7

    # get number of purchasers for everyday
    for i in range(len(total_users_7_compare_average)):
        for j in range(len(unique_user_purchases)):
            if (unique_user_purchases[1][j] == dates_from_7_days_ago[i]):
                total_users_7_compare_average[i] = total_users_7_compare_average[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases')

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day_7_compare_average = [0,0,0,0,0,0,0]

    # get total for everyday
    for i in range(len(total_day_7_compare_average)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_7_days_ago[i]):
                total_day_7_compare_average[i] += round(data[2][j], 2)

    # round numbers
    for i in range(len(total_day_7_compare_average)):
        total_day_7_compare_average[i] = round(total_day_7_compare_average[i], 2)

    # get average
    average_7_compare_average = [0] * 7

    for i in range(len(average_7_compare_average)):
        if (total_users_7_compare_average[i] != 0):
            average_7_compare_average[i] = total_day_7_compare_average[i] / total_users_7_compare_average[i]

    # total average

    # total number of users
    total_users_number_7_compare_average = 0

    for i in range(len(total_users_7_compare_average)):
        total_users_number_7_compare_average += total_users_7_compare_average[i]

    # total number
    total_compare_average_1 = 0

    for i in range(len(total_day_7_compare_average)):
        total_compare_average_1 += total_day_7_compare_average[i]

    # get average
    average_total_7_compare_average = 0

    if (total_users_number_7_compare_average != 0):
        average_total_7_compare_average = total_compare_average_1 / total_users_number_7_compare_average

    # --- average purchase revenue per date last 30 days ---

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_30_dates[0], last_30_dates[-1]))

    # fetch data
    rows_average_30 = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data_average_30 = pd.DataFrame.from_dict(rows_average_30)

    data_average_30.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases_average_30 = data_average_30

    # number of users
    total_users_30 = [0] * 30

    # get number of purchasers for everyday
    for i in range(len(total_users_30)):
        for j in range(len(unique_user_purchases_average_30)):
            if (unique_user_purchases_average_30[1][j] == last_30_dates[i]):
                total_users_30[i] = total_users_30[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_30_dates[0], last_30_dates[-1]))

    rows_average_30 = cur.fetchall()

    # turn dictionary into dataframe
    data_average_30 = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day_30 = [0] * 30

    # get total for everyday
    for i in range(len(total_day_30)):
        for j in range(len(data_average_30)):
            if (data_average_30[1][j] == last_30_dates[i]):
                total_day_30[i] += round(data_average_30[2][j], 2)

    # round numbers
    for i in range(len(total_day_30)):
        total_day_30[i] = round(total_day_30[i], 2)

    # get average
    average_30 = [0] * 30

    for i in range(len(average_30)):
        if (total_users_30[i] != 0):
            average_30[i] = total_day_30[i] / total_users_30[i]

    # total average

    # total number of users
    total_users_number_30 = 0

    for i in range(len(total_users_30)):
        total_users_number_30 += total_users_30[i]

    # total number
    total_average_30 = 0

    for i in range(len(total_day_30)):
        total_average_30 += total_day_30[i]

    # get average
    average_total_30 = 0

    if (total_users_number_30 != 0):
        average_total_30 = total_average_30 / total_users_number_30

    # --- average purchase revenue per date last 30 days compare ---

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases')

    # fetch data
    rows = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases = data

    # number of users
    total_users_30_compare = [0] * 30

    # get number of purchasers for everyday
    for i in range(len(total_users_30_compare)):
        for j in range(len(unique_user_purchases)):
            if (unique_user_purchases[1][j] == dates_from_30_days_ago[i]):
                total_users_30_compare[i] = total_users_30_compare[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases')

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day_30_compare = [0] * 30

    # get total for everyday
    for i in range(len(total_day_30_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_from_30_days_ago[i]):
                total_day_30_compare[i] += round(data[2][j], 2)

    # round numbers
    for i in range(len(total_day_30_compare)):
        total_day_30_compare[i] = round(total_day_30_compare[i], 2)

    # get average
    average_30_compare = [0] * 30

    for i in range(len(average_30_compare)):
        if (total_users_30_compare[i] != 0):
            average_30_compare[i] = total_day_30_compare[i] / total_users_30_compare[i]

    # total average

    # total number of users
    total_users_number_30_compare = 0

    for i in range(len(total_users_30_compare)):
        total_users_number_30_compare += total_users_30_compare[i]

    # total number
    total_30_compare = 0

    for i in range(len(total_day_30_compare)):
        total_30_compare += total_day_30_compare[i]

    # get average
    average_total_30_compare = 0

    if (total_users_number_30_compare != 0):
        average_total_30_compare = round(total_30_compare / total_users_number_30_compare)

    # --- average purchase revenue per date last 60 days ---

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_60_dates[0], last_60_dates[-1]))

    # fetch data
    rows = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases = data

    # number of users
    total_users_60 = [0] * 60

    # get number of purchasers for everyday
    for i in range(len(total_users_60)):
        for j in range(len(unique_user_purchases)):
            if (unique_user_purchases[1][j] == last_60_dates[i]):
                total_users_60[i] = total_users_60[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_60_dates[0], last_60_dates[-1]))

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day_60 = [0] * 60

    # get total for everyday
    for i in range(len(total_day_60)):
        for j in range(len(data)):
            if (data[1][j] == last_60_dates[i]):
                total_day_60[i] += round(data[2][j], 2)

    # round numbers
    for i in range(len(total_day_60)):
        total_day_60[i] = round(total_day_60[i], 2)

    # get average
    average_60 = [0] * 60

    for i in range(len(average_60)):
        if (total_users_60[i] != 0):
            average_60[i] = total_day_60[i] / total_users_60[i]

    # total average

    # total number of users
    total_users_number_60 = 0

    for i in range(len(total_users_60)):
        total_users_number_60 += total_users_60[i]

    # total number
    total = 0

    for i in range(len(total_day_60)):
        total += total_day_60[i]

    # get average
    average_total_60 = 0

    if (total_users_number_60 != 0):
        average_total_60 = round(total / total_users_number_60)

    # --- average purchase revenue per date last 60 days compare ---

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases')

    # fetch data
    rows = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases = data

    # number of users
    total_users_60_compare = [0] * 60

    # get number of purchasers for everyday
    for i in range(len(total_users_60_compare)):
        for j in range(len(unique_user_purchases)):
            if (unique_user_purchases[1][j] == dates_ending_60_days_ago[i]):
                total_users_60_compare[i] = total_users_60_compare[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases')

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day_60_compare = [0] * 60

    # get total for everyday
    for i in range(len(total_day_60_compare)):
        for j in range(len(data)):
            if (data[1][j] == dates_ending_60_days_ago[i]):
                total_day_60_compare[i] += round(data[2][j], 2)

    # round numbers
    for i in range(len(total_day_60_compare)):
        total_day_60_compare[i] = round(total_day_60_compare[i], 2)

    # get average
    average_60_compare = [0] * 60

    for i in range(len(average_60_compare)):
        if (total_users_60_compare[i] != 0):
            average_60_compare[i] = total_day_60_compare[i] / total_users_60_compare[i]

    # total average

    # total number of users
    total_users_number_60_compare = 0

    for i in range(len(total_users_60_compare)):
        total_users_number_60_compare += total_users_60_compare[i]

    # total number
    total_compare_3 = 0

    for i in range(len(total_day_60_compare)):
        total_compare_3 += total_day_60_compare[i]

    # get average
    average_total_60_compare = 0

    if (total_users_number_60_compare != 0):
        average_total_60_compare = round(total_compare_3 / total_users_number_60_compare)

    # --- items that were purchased more last 7 days ---
    cur.execute('SELECT p.name AS product_name, pu.product_id, SUM(pu.quantity) AS total_quantity, SUM(pu.total_price) AS total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ? GROUP BY pu.product_id, p.name ORDER BY total_quantity DESC LIMIT 7', (last_7_dates[0], last_7_dates[-1]))

    rows_purchases_last_7 = cur.fetchall()

    # turn dictionary into dataframe
    data_purchases_last_7 = pd.DataFrame(rows_purchases_last_7, columns=['product_name', 'product_id', 'total_quantity', 'total_price'])

    items_7 = []

    quantity_7 = []

    items_7 = data_purchases_last_7['product_name'].tolist()

    quantity_7 = data_purchases_last_7['total_quantity'].astype(int).tolist()

    # --- items that were purchased more last 7 days compare ---
    cur.execute('SELECT p.name AS product_name, pu.product_id, SUM(pu.quantity) AS total_quantity, SUM(pu.total_price) AS total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ? GROUP BY pu.product_id, p.name ORDER BY total_quantity DESC LIMIT 7', (dates_from_7_days_ago[0], dates_from_7_days_ago[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with explicit column names
    data = pd.DataFrame(rows, columns=['product_name', 'product_id', 'total_quantity', 'total_price'])

    # Filter the DataFrame
    filtered_data = data[data['product_name'].isin(items_7)]

    items_7_compare = []

    quantity_7_compare = []

    items_7_compare = filtered_data['product_name'].tolist()

    quantity_7_compare = filtered_data['total_quantity'].astype(int).tolist()

    # --- Top 7 most purchased items in the last 30 days ---
    cur.execute('SELECT p.name AS product_name, pu.product_id, SUM(pu.quantity) AS total_quantity, SUM(pu.total_price) AS total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ? GROUP BY pu.product_id, p.name ORDER BY total_quantity DESC LIMIT 7', (last_30_dates[0], last_30_dates[-1]))

    rows_30 = cur.fetchall()

    data_30 = pd.DataFrame(rows_30, columns=['product_name', 'product_id', 'total_quantity', 'total_price'])
    
    items_30 = data_30['product_name'].tolist()
    
    quantity_30 = data_30['total_quantity'].astype(int).tolist()

    # --- Compare with top items from the previous 30 days ---
    cur.execute('SELECT p.name AS product_name, pu.product_id, SUM(pu.quantity) AS total_quantity, SUM(pu.total_price) AS total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ? GROUP BY pu.product_id, p.name ORDER BY total_quantity DESC LIMIT 7', (dates_from_30_days_ago[0], dates_from_30_days_ago[-1]))
    
    rows_30_compare = cur.fetchall()
    
    data_30_compare = pd.DataFrame(rows_30_compare, columns=['product_name', 'product_id', 'total_quantity', 'total_price'])
    
    filtered_data_30 = data_30_compare[data_30_compare['product_name'].isin(items_30)]
    
    items_30_compare = filtered_data_30['product_name'].tolist()
    
    quantity_30_compare = filtered_data_30['total_quantity'].astype(int).tolist()

    # --- items that were purchased more last 60 days ---
    cur.execute('SELECT p.name AS product_name, pu.product_id, SUM(pu.quantity) AS total_quantity, SUM(pu.total_price) AS total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ? GROUP BY pu.product_id, p.name ORDER BY total_quantity DESC LIMIT 7', (last_60_dates[0], last_60_dates[-1]))

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    items_60 = []

    quantity_60 = []

    for i in range(len(data)):
        items_60.append(data[0][i])

    for i in range(len(data)):
        quantity_60.append(int(data[2][i]))

    # --- items that were purchased more last 60 days compare ---
    cur.execute('SELECT p.name AS product_name, pu.product_id, SUM(pu.quantity) AS total_quantity, SUM(pu.total_price) AS total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ? GROUP BY pu.product_id, p.name ORDER BY total_quantity DESC LIMIT 7', (dates_ending_60_days_ago[0], dates_ending_60_days_ago[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with explicit column names
    data = pd.DataFrame(rows, columns=['product_name', 'product_id', 'total_quantity', 'total_price'])

    # Filter the DataFrame
    filtered_data = data[data['product_name'].isin(items_60)]

    items_60_compare = []

    quantity_60_compare = []

    items_60_compare = filtered_data['product_name'].tolist()

    quantity_60_compare = filtered_data['total_quantity'].astype(int).tolist()

    # /* --- active users compare against data --- */

    # --- active users ---
    # get the active users user ids
    cur.execute('SELECT user_id FROM user_activity WHERE login_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    user_ids_data = cur.fetchall()

    # Flatten the list of tuples
    active_users_user_ids = [user_id[0] for user_id in user_ids_data]

    # --- revenue  7 --- 

    cur.execute('SELECT total_price, purchase_date, user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with column names
    data = pd.DataFrame(rows, columns=['total_price', 'purchase_date', 'user_id'])

    # Initialize revenue tracker
    total_revenue_7_compare_against = [0] * 7

    # Loop over dates and calculate total revenue for active users
    for i, date in enumerate(last_7_dates):
        # Filter for matching date and active user
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        
        total_revenue_7_compare_against[i] = daily_data['total_price'].sum()

    # total revenue
    total_revenue1_compare_against = 0

    for i in range(len(total_revenue_7_compare_against)):
        total_revenue1_compare_against += total_revenue_7_compare_against[i]

    # --- revenue  7 compare --- 

    cur.execute('SELECT total_price, purchase_date, user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (dates_from_7_days_ago[0], dates_from_7_days_ago[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with column names
    data = pd.DataFrame(rows, columns=['total_price', 'purchase_date', 'user_id'])

    # Initialize revenue tracker
    total_revenue_7_compare_compare_against = [0] * 7

    # Loop over dates and calculate total revenue for active users
    for i, date in enumerate(dates_from_7_days_ago):
        # Filter for matching date and active user
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        
        total_revenue_7_compare_compare_against[i] = daily_data['total_price'].sum()

    # total revenue
    total_revenue1_compare_compare_against = 0

    for i in range(len(total_revenue_7_compare_compare_against)):
        total_revenue1_compare_compare_against += total_revenue_7_compare_compare_against[i]

     # --- revenue  30 --- 

    cur.execute('SELECT total_price, purchase_date, user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_30_dates[0], last_30_dates[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with column names
    data = pd.DataFrame(rows, columns=['total_price', 'purchase_date', 'user_id'])

    # Initialize revenue tracker
    total_revenue_30_compare_against = [0] * 30

    # Loop over dates and calculate total revenue for active users
    for i, date in enumerate(last_30_dates):
        # Filter for matching date and active user
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        
        total_revenue_30_compare_against[i] = daily_data['total_price'].sum()

    # total revenue
    total_revenue2_compare_against = 0

    for i in range(len(total_revenue_30_compare_against)):
        total_revenue2_compare_against += total_revenue_30_compare_against[i]

    # --- revenue  30 compare --- 

    cur.execute('SELECT total_price, purchase_date, user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (dates_from_30_days_ago[0], dates_from_30_days_ago[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with column names
    data = pd.DataFrame(rows, columns=['total_price', 'purchase_date', 'user_id'])

    # Initialize revenue tracker
    total_revenue_30_compare_compare_against = [0] * 30

    # Loop over dates and calculate total revenue for active users
    for i, date in enumerate(dates_from_30_days_ago):
        # Filter for matching date and active user
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        
        total_revenue_30_compare_compare_against[i] = daily_data['total_price'].sum()

    # total revenue
    total_revenue2_compare_compare_against = 0

    for i in range(len(total_revenue_30_compare_compare_against)):
        total_revenue2_compare_compare_against += total_revenue_30_compare_compare_against[i]

    # --- revenue  60 --- 

    cur.execute('SELECT total_price, purchase_date, user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_60_dates[0], last_60_dates[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with column names
    data = pd.DataFrame(rows, columns=['total_price', 'purchase_date', 'user_id'])

    # Initialize revenue tracker
    total_revenue_60_compare_against = [0] * 60

    # Loop over dates and calculate total revenue for active users
    for i, date in enumerate(last_60_dates):
        # Filter for matching date and active user
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        
        total_revenue_60_compare_against[i] = daily_data['total_price'].sum()

    # total revenue
    total_revenue3_compare_against = 0

    for i in range(len(total_revenue_60_compare_against)):
        total_revenue3_compare_against += total_revenue_60_compare_against[i]

    # --- revenue  60 compare --- 

    cur.execute('SELECT total_price, purchase_date, user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (dates_ending_60_days_ago[0], dates_ending_60_days_ago[-1]))

    rows = cur.fetchall()

    # Convert to DataFrame with column names
    data = pd.DataFrame(rows, columns=['total_price', 'purchase_date', 'user_id'])

    # Initialize revenue tracker
    total_revenue_60_compare_compare_against = [0] * 60

    # Loop over dates and calculate total revenue for active users
    for i, date in enumerate(dates_ending_60_days_ago):
        # Filter for matching date and active user
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        
        total_revenue_60_compare_compare_against[i] = daily_data['total_price'].sum()

    # total revenue
    total_revenue3_compare_compare_against = 0

    for i in range(len(total_revenue_60_compare_compare_against)):
        total_revenue3_compare_compare_against += total_revenue_60_compare_compare_against[i]

    # --- active users total purchasers ---

    # --- purchasers 7 ---

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])

    total_purchasers_7_compare_against = [0] * 7

    for i, date in enumerate(last_7_dates):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        total_purchasers_7_compare_against[i] = daily_data['user_id'].nunique()

    total_purchasers1_compare_against = sum(total_purchasers_7_compare_against)


    # --- purchasers 7 compare ---

      # --- purchasers 7 compare ---

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (dates_from_7_days_ago[0], dates_from_7_days_ago[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])

    total_purchasers_7_compare_compare_against = [0] * 7

    for i, date in enumerate(dates_from_7_days_ago):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        total_purchasers_7_compare_compare_against[i] = daily_data['user_id'].nunique()

    total_purchasers1_compare_compare_against = sum(total_purchasers_7_compare_compare_against)


    # --- purchasers 30 ---

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_30_dates[0], last_30_dates[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])

    total_purchasers_30_compare_against = [0] * 30

    for i, date in enumerate(last_30_dates):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        total_purchasers_30_compare_against[i] = daily_data['user_id'].nunique()

    total_purchasers2_compare_against = sum(total_purchasers_30_compare_against)

    # --- purchasers 30 compare ---

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (dates_from_30_days_ago[0], dates_from_30_days_ago[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])

    total_purchasers_30_compare_compare_against = [0] * 30

    for i, date in enumerate(dates_from_30_days_ago):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        total_purchasers_30_compare_compare_against[i] = daily_data['user_id'].nunique()

    total_purchasers2_compare_compare_against = sum(total_purchasers_30_compare_compare_against)

    # --- purchasers 60 ---

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_60_dates[0], last_60_dates[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])

    total_purchasers_60_compare_against = [0] * 60

    for i, date in enumerate(last_60_dates):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        total_purchasers_60_compare_against[i] = daily_data['user_id'].nunique()

    total_purchasers3_compare_against = sum(total_purchasers_60_compare_against)

    # --- purchasers 60 compare ---

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (dates_ending_60_days_ago[0], dates_ending_60_days_ago[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])

    total_purchasers_60_compare_compare_against = [0] * 60

    for i, date in enumerate(dates_ending_60_days_ago):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        total_purchasers_60_compare_compare_against[i] = daily_data['user_id'].nunique()

    total_purchasers3_compare_compare_against = sum(total_purchasers_60_compare_compare_against)



    # /* --- first purchasers --- */
    
    # --- first time purchasers 7 compare against ---

    first_purchasers7_compare_against = [0] * 7

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (last_7_dates[0], last_7_dates[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i, date in enumerate(last_7_dates):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        first_purchasers7_compare_against[i] = daily_data['user_id'].nunique()

    first_purchasers1_compare_against = sum(first_purchasers7_compare_against)

    # --- first time purchasers 7 compare compare against ---

    first_purchasers7_compare_compare_against = [0] * 7

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (dates_from_7_days_ago[0], dates_from_7_days_ago[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i, date in enumerate(dates_from_7_days_ago):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        first_purchasers7_compare_compare_against[i] = daily_data['user_id'].nunique()

    first_purchasers1_compare_compare_against = sum(first_purchasers7_compare_compare_against)

    # --- first time purchasers 30 compare against ---

    first_purchasers30_compare_against = [0] * 30

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (last_30_dates[0], last_30_dates[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i, date in enumerate(last_30_dates):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        first_purchasers30_compare_against[i] = daily_data['user_id'].nunique()

    first_purchasers2_compare_against = sum(first_purchasers30_compare_against)

    # --- first time purchasers 30 compare compare against ---

    first_purchasers30_compare_compare_against = [0] * 30

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (dates_from_30_days_ago[0], dates_from_30_days_ago[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i, date in enumerate(dates_from_30_days_ago):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        first_purchasers30_compare_compare_against[i] = daily_data['user_id'].nunique()

    first_purchasers2_compare_compare_against = sum(first_purchasers30_compare_compare_against)

    # --- first time purchasers 60 compare against ---

    first_purchasers60_compare_against = [0] * 60

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (last_60_dates[0], last_60_dates[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i, date in enumerate(last_60_dates):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        first_purchasers60_compare_against[i] = daily_data['user_id'].nunique()

    first_purchasers3_compare_against = sum(first_purchasers60_compare_against)

    # --- first time purchasers 60 compare compare against ---

    first_purchasers60_compare_compare_against = [0] * 60

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE user_id NOT IN (SELECT user_id FROM purchases WHERE purchase_date BETWEEN (?) AND (?) GROUP BY user_id HAVING COUNT(user_id) > 1)', (dates_ending_60_days_ago[0], dates_ending_60_days_ago[-1]))
    rows = cur.fetchall()
    data = pd.DataFrame(rows, columns=['user_id', 'purchase_date'])
    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i, date in enumerate(dates_ending_60_days_ago):
        daily_data = data[(data['purchase_date'] == date) & (data['user_id'].isin(active_users_user_ids))]
        first_purchasers60_compare_compare_against[i] = daily_data['user_id'].nunique()

    first_purchasers3_compare_compare_against = sum(first_purchasers60_compare_compare_against)


    # --- most purchased items ---

    # --- items that were purchased more last 7 days (COMPARE AGAINST - ACTIVE USERS ONLY) ---

    cur.execute('SELECT pu.user_id, p.name AS product_name, pu.product_id, pu.quantity, pu.total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ?', (last_7_dates[0], last_7_dates[-1]))
    rows_purchases_last_7 = cur.fetchall()

    data_purchases_last_7 = pd.DataFrame(rows_purchases_last_7, columns=['user_id', 'product_name', 'product_id', 'quantity', 'total_price'])

    # keep only active users
    data_purchases_last_7 = data_purchases_last_7[data_purchases_last_7['user_id'].isin(active_users_user_ids)]

    # group by product
    grouped_data_last_7 = data_purchases_last_7.groupby(['product_id', 'product_name']).agg(
        total_quantity=('quantity', 'sum'),
        total_price=('total_price', 'sum')
    ).reset_index()

    # order by quantity descending
    grouped_data_last_7 = grouped_data_last_7.sort_values(by='total_quantity', ascending=False)

    # top 7 products
    grouped_data_last_7 = grouped_data_last_7.head(7)

    # items and quantities
    items_7_compare_against = grouped_data_last_7['product_name'].tolist()

    quantity_7_compare_against = grouped_data_last_7['total_quantity'].astype(int).tolist()




    # --- items that were purchased more previous 7 days (COMPARE COMPARE AGAINST - ACTIVE USERS ONLY) ---

    cur.execute('SELECT pu.user_id, p.name AS product_name, pu.product_id, pu.quantity, pu.total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ?', (dates_from_7_days_ago[0], dates_from_7_days_ago[-1]))
    rows_purchases_previous_7 = cur.fetchall()

    data_purchases_previous_7 = pd.DataFrame(rows_purchases_previous_7, columns=['user_id', 'product_name', 'product_id', 'quantity', 'total_price'])

    # keep only active users
    data_purchases_previous_7 = data_purchases_previous_7[data_purchases_previous_7['user_id'].isin(active_users_user_ids)]

    # group by product
    grouped_data_previous_7 = data_purchases_previous_7.groupby(['product_id', 'product_name']).agg(
        total_quantity=('quantity', 'sum'),
        total_price=('total_price', 'sum')
    ).reset_index()

    # order by quantity descending
    grouped_data_previous_7 = grouped_data_previous_7.sort_values(by='total_quantity', ascending=False)

    # ❗FILTER ONLY ITEMS from Compare Against
    filtered_data_previous_7 = grouped_data_previous_7[grouped_data_previous_7['product_name'].isin(items_7_compare_against)]

    # keep the same items and order
    items_7_compare_compare_against = filtered_data_previous_7['product_name'].tolist()
    quantity_7_compare_compare_against = filtered_data_previous_7['total_quantity'].astype(int).tolist()




    # --- items that were purchased more last 30 days (COMPARE AGAINST - ACTIVE USERS ONLY) ---

    cur.execute('SELECT pu.user_id, p.name AS product_name, pu.product_id, pu.quantity, pu.total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ?', (last_30_dates[0], last_30_dates[-1]))
    rows_purchases_last_30 = cur.fetchall()

    data_purchases_last_30 = pd.DataFrame(rows_purchases_last_30, columns=['user_id', 'product_name', 'product_id', 'quantity', 'total_price'])

    # keep only active users
    data_purchases_last_30 = data_purchases_last_30[data_purchases_last_30['user_id'].isin(active_users_user_ids)]

    # group by product
    grouped_data_last_30 = data_purchases_last_30.groupby(['product_id', 'product_name']).agg(
        total_quantity=('quantity', 'sum'),
        total_price=('total_price', 'sum')
    ).reset_index()

    # order by quantity descending
    grouped_data_last_30 = grouped_data_last_30.sort_values(by='total_quantity', ascending=False)

    # top 7 products
    grouped_data_last_30 = grouped_data_last_30.head(7)

    # lists
    items_30_compare_against = grouped_data_last_30['product_name'].tolist()
    quantity_30_compare_against = grouped_data_last_30['total_quantity'].astype(int).tolist()





    # --- items that were purchased more previous 30 days (COMPARE COMPARE AGAINST - ACTIVE USERS ONLY) ---

    cur.execute('SELECT pu.user_id, p.name AS product_name, pu.product_id, pu.quantity, pu.total_price FROM purchases pu JOIN products p ON pu.product_id = p.id WHERE pu.purchase_date BETWEEN ? AND ?', (dates_from_30_days_ago[0], dates_from_30_days_ago[-1]))
    rows_purchases_previous_30 = cur.fetchall()

    data_purchases_previous_30 = pd.DataFrame(rows_purchases_previous_30, columns=['user_id', 'product_name', 'product_id', 'quantity', 'total_price'])

    # keep only active users
    data_purchases_previous_30 = data_purchases_previous_30[data_purchases_previous_30['user_id'].isin(active_users_user_ids)]

    # group by product
    grouped_data_previous_30 = data_purchases_previous_30.groupby(['product_id', 'product_name']).agg(
        total_quantity=('quantity', 'sum'),
        total_price=('total_price', 'sum')
    ).reset_index()

    # order by quantity descending
    grouped_data_previous_30 = grouped_data_previous_30.sort_values(by='total_quantity', ascending=False)

    # filter to only products that existed in compare against
    filtered_data_previous_30 = grouped_data_previous_30[grouped_data_previous_30['product_name'].isin(items_30_compare_against)]

    # lists
    items_30_compare_compare_against = filtered_data_previous_30['product_name'].tolist()
    quantity_30_compare_compare_against = filtered_data_previous_30['total_quantity'].astype(int).tolist()




    # close database
    con.commit()

    con.close()

    return render_template('overview.html', last_7_days=last_7_days, last_30_days=last_30_days, last_60_days=last_60_days, total_revenue_7=total_revenue_7, total_revenue1=total_revenue1, total_revenue_7_comparison=total_revenue_7_comparison, total_revenue1_comparison=total_revenue1_comparison, total_revenue_30_comparison=total_revenue_30_comparison, total_revenue2_comparison=total_revenue2_comparison, total_revenue_60_comparison=total_revenue_60_comparison, total_revenue3_comparison=total_revenue3_comparison, total_revenue_30=total_revenue_30, total_revenue2=total_revenue2, total_revenue_60=total_revenue_60, total_revenue3=total_revenue3, total_purchasers_7=total_purchasers_7, total_purchasers1=total_purchasers1, total_purchasers_30=total_purchasers_30, total_purchasers2=total_purchasers2, total_purchasers_60=total_purchasers_60, total_purchasers3=total_purchasers3, total_purchasers_7_compare=total_purchasers_7_compare, total_purchasers1_compare=total_purchasers1_compare, total_purchasers_30_compare=total_purchasers_30_compare, total_purchasers2_compare=total_purchasers2_compare, total_purchasers_60_compare=total_purchasers_60_compare, total_purchasers3_compare=total_purchasers3_compare,first_purchasers7=first_purchasers7, first_purchasers1=first_purchasers1, first_purchasers30=first_purchasers30, first_purchasers2=first_purchasers2, first_purchasers60=first_purchasers60, first_purchasers3=first_purchasers3, first_purchasers7_compare=first_purchasers7_compare, first_purchasers1_compare=first_purchasers1_compare, first_purchasers30_compare=first_purchasers30_compare, first_purchasers2_compare=first_purchasers2_compare, first_purchasers60_compare=first_purchasers60_compare, first_purchasers3_compare=first_purchasers3_compare, average_7=average_7, average_total_7=average_total_7, average_30=average_30, average_total_30=average_total_30, average_60=average_60, average_total_60=average_total_60, average_7_compare_average=average_7_compare_average, average_total_7_compare_average=average_total_7_compare_average, average_30_compare=average_30_compare, average_total_30_compare=average_total_30_compare, average_60_compare=average_60_compare, average_total_60_compare=average_total_60_compare, items_7=items_7, quantity_7=quantity_7, items_7_compare=items_7_compare, quantity_7_compare=quantity_7_compare, items_30=items_30, quantity_30=quantity_30, items_30_compare=items_30_compare, quantity_30_compare=quantity_30_compare, items_60=items_60, quantity_60=quantity_60, items_60_compare=items_60_compare, quantity_60_compare=quantity_60_compare, total_revenue_7_compare_against=total_revenue_7_compare_against, total_revenue1_compare_against=total_revenue1_compare_against, total_revenue_7_compare_compare_against=total_revenue_7_compare_compare_against, total_revenue1_compare_compare_against=total_revenue1_compare_compare_against, total_revenue_30_compare_against=total_revenue_30_compare_against, total_revenue2_compare_against=total_revenue2_compare_against, total_revenue_30_compare_compare_against=total_revenue_30_compare_compare_against,total_revenue2_compare_compare_against=total_revenue2_compare_compare_against,total_revenue_60_compare_against=total_revenue_60_compare_against, total_revenue3_compare_against=total_revenue3_compare_against, total_revenue_60_compare_compare_against=total_revenue_60_compare_compare_against, total_revenue3_compare_compare_against=total_revenue3_compare_compare_against, total_purchasers_7_compare_against=total_purchasers_7_compare_against, total_purchasers1_compare_against=total_purchasers1_compare_against, total_purchasers_7_compare_compare_against=total_purchasers_7_compare_compare_against, total_purchasers1_compare_compare_against=total_purchasers1_compare_compare_against, total_purchasers_30_compare_against=total_purchasers_30_compare_against, total_purchasers2_compare_against=total_purchasers2_compare_against, total_purchasers_30_compare_compare_against=total_purchasers_30_compare_compare_against, total_purchasers2_compare_compare_against=total_purchasers2_compare_compare_against, total_purchasers_60_compare_against=total_purchasers_60_compare_against, total_purchasers3_compare_against=total_purchasers3_compare_against, total_purchasers_60_compare_compare_against=total_purchasers_60_compare_compare_against, total_purchasers3_compare_compare_against=total_purchasers3_compare_compare_against, first_purchasers7_compare_against=first_purchasers7_compare_against, first_purchasers1_compare_against=first_purchasers1_compare_against, first_purchasers7_compare_compare_against=first_purchasers7_compare_compare_against, first_purchasers1_compare_compare_against=first_purchasers1_compare_compare_against, first_purchasers30_compare_against=first_purchasers30_compare_against, first_purchasers2_compare_against=first_purchasers2_compare_against, first_purchasers30_compare_compare_against=first_purchasers30_compare_compare_against, first_purchasers2_compare_compare_against=first_purchasers2_compare_compare_against, first_purchasers60_compare_against=first_purchasers60_compare_against, first_purchasers3_compare_against=first_purchasers3_compare_against, first_purchasers60_compare_compare_against=first_purchasers60_compare_compare_against, first_purchasers3_compare_compare_against=first_purchasers3_compare_compare_against, items_7_compare_against=items_7_compare_against, quantity_7_compare_against=quantity_7_compare_against, items_7_compare_compare_against=items_7_compare_compare_against, quantity_7_compare_compare_against=quantity_7_compare_compare_against, items_30_compare_against=items_30_compare_against, quantity_30_compare_against=quantity_30_compare_against, items_30_compare_compare_against=items_30_compare_compare_against, quantity_30_compare_compare_against=quantity_30_compare_compare_against)

@app.route("/home")
def home():
    # get last 7 days
    last_7_days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(6, -1, -1)]

    # get last 7 dates
    last_7_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]

    # connect to database
    con = sqlite3.connect("database.db")

    # cursor
    cur = con.cursor()

    # average purchase revenue per date

    # get columns for the unique users that have purchased
    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    # fetch data
    rows = cur.fetchall()

    # count unique purchasers for each date

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    # unique users that purchased
    unique_user_purchases = data

    # number of users
    total_users = [0,0,0,0,0,0,0]

    # get number of purchasers for every day
    for i in range(len(total_users)):
        for j in range(len(unique_user_purchases)):
            if (unique_user_purchases[1][j] == last_7_dates[i]):
                total_users[i] = total_users[i] + 1

    # get data for purchases
    cur.execute('SELECT user_id, purchase_date, total_price FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    # turn dictionary into dataframe
    data = pd.DataFrame.from_dict(rows)

    # total amount spent by users per day 
    total_day = [0,0,0,0,0,0,0]

    # get total for every day
    for i in range(len(total_day)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                total_day[i] += round(data[2][j], 2)

    # round numbers
    for i in range(len(total_day)):
        total_day[i] = round(total_day[i], 2)

    # get average
    average = [0,0,0,0,0,0,0]

    for i in range(len(average)):
        if (total_users[i] != 0):
            average[i] = total_day[i] / total_users[i]

    # total average

    # total number of users
    total_users_number = 0

    for i in range(len(total_users)):
        total_users_number += total_users[i]

    # total number
    total = 0

    for i in range(len(total_day)):
        total += total_day[i]

    # get average
    average_total = 0

    if (total_users_number != 0):
        average_total = total / total_users_number

    # active users
    active_users = [0,0,0,0,0,0,0]

    # get data of this week
    cur.execute('SELECT user_id, login_date FROM user_activity WHERE login_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    # for each date count how many active users there are
    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(active_users)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                active_users[i] = active_users[i] + 1

    # total active users
    total_active = 0

    for i in range(len(active_users)):
        total_active += active_users[i]

    # count events
    count_events = [0,0,0,0,0,0,0]

    # count checkout and purchases
    cur.execute('SELECT id, action_date FROM cart_actions')

    count_events_rows = cur.fetchall()

    for i in range(len(count_events)):
        for j in range(len(count_events_rows)):
            if (count_events_rows[j][1] == last_7_dates[i]):
                count_events[i] += 1

    # add purchases to events
    cur.execute('SELECT id, purchase_date FROM purchases')

    count_purchases_rows = cur.fetchall()

    for i in range(len(count_events)):
        for j in range(len(count_purchases_rows)):
            if (count_purchases_rows[j][1] == last_7_dates[i]):
                count_events[i] += 1

    # total event count
    total_count_events = 0

    for i in range(len(count_events)):
        total_count_events += count_events[i]

    # total purchasers for each date
    total_purchasers = [0,0,0,0,0,0,0]

    cur.execute('SELECT user_id, purchase_date FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    data = pd.DataFrame.from_dict(rows)

    data.drop_duplicates(keep="first", inplace=True, ignore_index=True)

    for i in range(len(total_purchasers)):
        for j in range(len(data)):
            if (data[1][j] == last_7_dates[i]):
                total_purchasers[i] = total_purchasers[i] + 1

    total_purchasers1 = 0
        
    for i in range(len(total_purchasers)):
        total_purchasers1 += total_purchasers[i]

    # get top 10 most popular countries between users
    cur.execute('SELECT id, COUNT(countries), countries FROM users GROUP BY countries ORDER BY COUNT(countries) DESC LIMIT 10')

    top_countries = cur.fetchall()

    # seperate countries from count
    countries_count = []

    countries = []

    # count and countries
    for i in range(len(top_countries)):
        # count
        countries_count.append(top_countries[i][1])

        # countries
        countries.append(top_countries[i][2])

    # new users
    cur.execute('SELECT COUNT(countries), countries FROM users WHERE created_at BETWEEN (?) AND (?) GROUP BY countries ORDER BY COUNT(countries) DESC LIMIT 5', ("01-01-2024", last_7_dates[-1]))
    
    new_users = cur.fetchall()

    # seperate countries from count
    new_users_count = []

    new_users_countries = []

    # count and countries
    for i in range(len(new_users)):
        # count
        new_users_count.append(new_users[i][0])

        # countries
        new_users_countries.append(new_users[i][1])

    # active users
    cur.execute('SELECT COUNT(countries), countries FROM user_activity JOIN users ON user_activity.user_id = users.id WHERE login_date BETWEEN (?) AND (?) GROUP BY countries ORDER BY COUNT(countries) DESC LIMIT 5', ("01-01-2024", last_7_dates[-1]))

    active_users = cur.fetchall()

    # seperate countries from count
    active_users_count = []

    active_users_countries = []

    # count and countries
    for i in range(len(active_users)):
        # count
        active_users_count.append(active_users[i][0])

        # countries
        active_users_countries.append(active_users[i][1])

    # most viewed products last 7 days
    cur.execute('SELECT COUNT(product_id), name, view_date FROM product_views JOIN products ON product_views.product_id = products.id WHERE view_date BETWEEN (?) AND (?) GROUP BY product_id ORDER BY COUNT(product_id) DESC LIMIT 5', (last_7_dates[0], last_7_dates[-1]))

    most_viewed_products_data_last7 = cur.fetchall()

    # seperate countries from count
    most_viewed_products_count_last7 = []

    most_viewed_products_names_last7 = []

    # count and products
    for i in range(len(most_viewed_products_data_last7)):
        # count
        most_viewed_products_count_last7.append(most_viewed_products_data_last7[i][0])

        # products
        most_viewed_products_names_last7.append(most_viewed_products_data_last7[i][1])

    # most viewed products last 14 days
    
    # get last 14 dates
    last_14_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(13, -1, -1)]

    cur.execute('SELECT COUNT(product_id), name, view_date FROM product_views JOIN products ON product_views.product_id = products.id WHERE view_date BETWEEN (?) AND (?) GROUP BY product_id ORDER BY COUNT(product_id) DESC LIMIT 5', (last_14_dates[0], last_14_dates[-1]))

    most_viewed_products_data_last14 = cur.fetchall()

    # seperate countries from count
    most_viewed_products_count_last14 = []

    most_viewed_products_names_last14 = []

    # count and products
    for i in range(len(most_viewed_products_data_last14)):
        # count
        most_viewed_products_count_last14.append(most_viewed_products_data_last14[i][0])

        # products
        most_viewed_products_names_last14.append(most_viewed_products_data_last14[i][1])

    # most viewed products last 14 days
    
    # get last 28 dates
    last_28_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(27, -1, -1)]

    cur.execute('SELECT COUNT(product_id), name, view_date FROM product_views JOIN products ON product_views.product_id = products.id WHERE view_date BETWEEN (?) AND (?) GROUP BY product_id ORDER BY COUNT(product_id) DESC LIMIT 5', (last_28_dates[0], last_28_dates[-1]))

    most_viewed_products_data_last28 = cur.fetchall()

    # seperate countries from count
    most_viewed_products_count_last28 = []

    most_viewed_products_names_last28 = []

    # count and products
    for i in range(len(most_viewed_products_data_last28)):
        # count
        most_viewed_products_count_last28.append(most_viewed_products_data_last28[i][0])

        # products
        most_viewed_products_names_last28.append(most_viewed_products_data_last28[i][1])

    # --- users location for heatmap ---
    cur.execute('SELECT latitude, longitude FROM user_location')

    users_location = cur.fetchall()

    # close database
    con.commit()

    con.close()

    return render_template('home.html', average=average, last_7_days=last_7_days, average_total=average_total, active_users=active_users, total_active=total_active, count_events=count_events, total_count_events=total_count_events, total_purchasers1=total_purchasers1, total_purchasers=total_purchasers, countries_count=countries_count, countries=countries, new_users_countries=new_users_countries, new_users_count=new_users_count, active_users_count=active_users_count, active_users_countries=active_users_countries, most_viewed_products_count_last7=most_viewed_products_count_last7, most_viewed_products_names_last7=most_viewed_products_names_last7, most_viewed_products_count_last14=most_viewed_products_count_last14, most_viewed_products_names_last14=most_viewed_products_names_last14, most_viewed_products_count_last28=most_viewed_products_count_last28, most_viewed_products_names_last28=most_viewed_products_names_last28, users_location=users_location)

@app.route("/behavioralInsights")
def behavioralInsights():

    # connect to database
    con = sqlite3.connect("database.db")

    # cursor
    cur = con.cursor()

    # get all from user location join to get name
    cur.execute('SELECT name, latitude, longitude, street_address FROM user_location JOIN users ON user_location.user_id = users.id')

    # store data of user location
    user_location = cur.fetchall()

    # --- users for audience ---
    cur.execute('SELECT COUNT(id) FROM users')

    users_audience = cur.fetchall()

    users_audience = users_audience[0][0]

    # --- non-purchasers for audience ---

    # all user ids
    cur.execute('SELECT id FROM users')

    rows = cur.fetchall()

    user_ids = []

    for row in rows:
        user_ids.append(row[0])

    # purchasers id
    cur.execute('SELECT user_id FROM purchases GROUP BY user_id')

    rows = cur.fetchall()

    purchasers = []

    for row in rows:
        purchasers.append(row[0])

    # if user id not in purchasers add count to non_purchasers
    non_purchasers_audience = 0

    for element in user_ids:
        if (element not in purchasers):
            non_purchasers_audience += 1

    # --- recently active users for audience (users who have logged in the last 30 days) ---
    
    # get last 7 dates
    last_7_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]

    cur.execute('SELECT COUNT(DISTINCT(user_id)) FROM user_activity WHERE login_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    users_last7_audience = cur.fetchall()

    users_last7_audience = users_last7_audience[0][0]

    # --- 7 day purchasers for audience ---
    cur.execute('SELECT COUNT(DISTINCT(user_id)) FROM purchases WHERE purchase_date BETWEEN (?) AND (?)', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    day7_purchase_audience = rows[0][0]

    # --- rank pages by views ---
    cur.execute('SELECT page_title, COUNT(page_title) FROM page_views GROUP BY page_title ORDER BY COUNT(page_title) DESC LIMIT 10')

    rows = cur.fetchall()

    pages_title_views = []

    pages_count_views = []

    # for row in rows:
    for row in rows:
        pages_title_views.append(row[0])

        pages_count_views.append(row[1])

    # --- count events ---

    # count add and checkout
    cur.execute('SELECT action FROM cart_actions')

    rows = cur.fetchall()

    add = 0

    checkout = 0

    for row in rows:
        if (row[0] == "add"):
            add += 1
        
        elif (row[0] == "checkout"):
            checkout += 1

    # count purchase
    cur.execute('SELECT COUNT(*) FROM purchases')

    rows = cur.fetchall()

    purchases = rows[0][0]

    # --- users logged day of week total ---
    cur.execute('SELECT user_id, login_date FROM user_activity')

    rows = cur.fetchall()

    # Create DataFrame with proper column names
    rows_dict = pd.DataFrame(rows, columns=['user_id', 'login_date'])

    # remove duplicates (if the same user_id logged in multiple times a day)
    rows_dict.drop_duplicates(subset=['user_id', 'login_date'], keep="first", inplace=True)

    # Initialize weekday counts (Monday=0 to Sunday=6)
    weekdays = [0] * 7

    # Initialize month counts (January=0 to December=11)
    months = [0] * 12

    for date_str in rows_dict['login_date']:

        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        
        # Count weekdays - much simpler approach
        weekday = date_obj.weekday()
        
        weekdays[weekday] += 1
        
        # Count months - note: months are 1-12 in datetime
        month = date_obj.month - 1  # convert to 0-based index
        
        months[month] += 1

    # --- users logged yearly ---
    current_year = datetime.now().year
    
    years_list = [current_year - i for i in range(4, -1, -1)]  # creates [current_year-4, ..., current_year]
    
    years = [0] * 5

    for date_str in rows_dict['login_date']:
        
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        
        year = date_obj.year
        
        if year in years_list:
            
            index = years_list.index(year)
            
            years[index] += 1

    # --- location of users that logged in this week ---
    cur.execute('SELECT DISTINCT user_location.user_id, latitude, longitude FROM user_activity JOIN user_location ON user_activity.user_id = user_location.user_id WHERE login_date BETWEEN ? AND ?', (last_7_dates[0], last_7_dates[-1]))

    rows = cur.fetchall()

    recently_active_latitude = []

    recently_active_longitude = []

    recently_active_userIds = []

    for row in rows:

        recently_active_userIds.append(row[0])

        recently_active_latitude.append(row[1])

        recently_active_longitude.append(row[2])

    # --- location of users that logged in the last 30 days and dont belong in the week array ---

    # last 30 dates
    last_30_dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(29, -1, -1)]

    cur.execute('SELECT DISTINCT user_location.user_id, latitude, longitude FROM user_activity JOIN user_location ON user_activity.user_id = user_location.user_id WHERE login_date BETWEEN ? AND ?', (last_30_dates[0], last_30_dates[-1]))

    rows = cur.fetchall()

    month_active_latitude = []

    month_active_longitude = []

    month_active_userIds = []

    for row in rows:

        if (row[0] not in recently_active_userIds):

            month_active_userIds.append(row[0])

            month_active_latitude.append(row[1])

            month_active_longitude.append(row[2])

    # close database
    con.commit()

    con.close()

    return render_template("behavioralInsights.html", user_location=user_location, users_audience=users_audience, non_purchasers_audience=non_purchasers_audience, users_last7_audience=users_last7_audience, day7_purchase_audience=day7_purchase_audience, pages_title_views=pages_title_views, pages_count_views=pages_count_views, add=add, checkout=checkout, purchases=purchases, weekdays=weekdays, months=months, years=years, recently_active_latitude=recently_active_latitude, recently_active_longitude=recently_active_longitude, month_active_latitude=month_active_latitude, month_active_longitude=month_active_longitude)

@app.route("/purchaseJourney")
def purchaseJourney():

    # connect to database
    con = sqlite3.connect("database.db")

    # cursor
    cur = con.cursor()

    # count
    cur.execute('SELECT device_category, COUNT(DISTINCT CASE WHEN source = "user_activity" THEN user_id END) AS unique_users, COUNT(DISTINCT CASE WHEN source = "product_views" THEN user_id END) AS unique_product_viewers, COUNT(DISTINCT CASE WHEN source = "cart_actions_add" THEN user_id END) AS unique_cart_adds, COUNT(DISTINCT CASE WHEN source = "cart_actions_checkout" THEN user_id END) AS unique_checkouts, COUNT(DISTINCT CASE WHEN source = "purchases" THEN user_id END) AS unique_purchasers FROM (SELECT user_id, device_category, "user_activity" AS source FROM user_activity UNION SELECT user_id, device_category, "product_views" AS source FROM product_views UNION SELECT user_id, device_category, "cart_actions_add" AS source FROM cart_actions WHERE action = "add" UNION SELECT user_id, device_category, "cart_actions_checkout" AS source FROM cart_actions WHERE action = "checkout" UNION SELECT user_id, device_category, "purchases" AS source FROM purchases) GROUP BY device_category')

    data = cur.fetchall()

    # get total for each column
    total = [0,0,0,0,0]

    for i in range(1,6):
        for j in range(len(data)):
            total[i - 1] += data[j][i]

    # part of total for first column
    partTotal_visitors = [0,0,0,0]

    for i in range(len(data)):
        partTotal_visitors[i] = round(data[i][1] / total[0] * 100)

    # part of total for second column
    partTotal_views = [0,0,0,0]

    for i in range(len(data)):
        partTotal_views[i] = round(data[i][2] / total[1] * 100)

    # part of total for third column
    partTotal_cart = [0,0,0,0]

    for i in range(len(data)):
        partTotal_cart[i] = round(data[i][3] / total[2] * 100)

    # part of total for fourth column
    partTotal_checkout = [0,0,0,0]

    for i in range(len(data)):
        partTotal_checkout[i] = round(data[i][4] / total[3] * 100)

    # part of total for fifth column
    partTotal_purchase = [0,0,0,0]

    for i in range(len(data)):
        partTotal_purchase[i] = round(data[i][5] / total[4] * 100)

    # drop offs
    d1 = round ( ( (total[0] - total[1]) / total[0] ) * 100 )

    d2 = round ( ( (total[1] - total[2]) / total[1] ) * 100 )

    d3 = round ( ( (total[2] - total[3]) / total[2] ) * 100 )

    d4 = round ( ( (total[3] - total[4]) / total[3] ) * 100 )

    # close database
    con.commit()

    con.close()

    return render_template("purchaseJourney.html", data=data, total=total, partTotal_visitors=partTotal_visitors, partTotal_views=partTotal_views, partTotal_cart=partTotal_cart, partTotal_checkout=partTotal_checkout, partTotal_purchase=partTotal_purchase, d1=d1, d2=d2, d3=d3, d4=d4)


@app.route("/products")
def products():
    con = sqlite3.connect("database.db")
    cur = con.cursor()

    # Get top 10 products with sales data
    cur.execute('''
        SELECT p.id, p.name, p.price, 
               SUM(COALESCE(pu.quantity, 0)) as total_sales,
               COUNT(pv.id) as total_views,
               SUM(pu.total_price) as total_revenue
        FROM products p
        LEFT JOIN purchases pu ON p.id = pu.product_id
        LEFT JOIN product_views pv ON p.id = pv.product_id
        GROUP BY p.id
        ORDER BY total_sales DESC
        LIMIT 10
    ''')
    top_products = [{
        'id': row[0],
        'name': row[1], 
        'price': row[2],
        'sales': row[3],
        'views': row[4],
        'revenue': row[5]
    } for row in cur.fetchall()]

    # Get sales trend data
    cur.execute('''
        SELECT strftime("%Y-%m", purchase_date) as month, 
               SUM(total_price) as monthly_sales
        FROM purchases
        GROUP BY month
        ORDER BY month
    ''')
    sales_trend = [{'month': row[0], 'sales': row[1]} for row in cur.fetchall()]

    # Get sales by price range
    cur.execute('''
        SELECT 
            CASE 
                WHEN p.price < 50 THEN 'Under $50'
                WHEN p.price BETWEEN 50 AND 100 THEN '$50-$100'
                WHEN p.price BETWEEN 100 AND 200 THEN '$100-$200'
                WHEN p.price BETWEEN 200 AND 500 THEN '$200-$500'
                ELSE '$500+'
            END as price_range,
            SUM(COALESCE(pu.quantity, 0)) as total_sales
        FROM products p
        LEFT JOIN purchases pu ON p.id = pu.product_id
        GROUP BY price_range
        ORDER BY total_sales DESC
    ''')
    sales_by_price = [{
        'range': row[0],
        'sales': row[1]
    } for row in cur.fetchall()]

    # Get monthly top products and prepare dataset
    cur.execute('''
        SELECT strftime("%Y-%m", pu.purchase_date) as month,
               p.name,
               SUM(pu.quantity) as monthly_sales
        FROM purchases pu
        JOIN products p ON pu.product_id = p.id
        GROUP BY month, p.name
        ORDER BY month, monthly_sales DESC
    ''')
    monthly_data = cur.fetchall()
    
    # Process monthly top products data - NEW IMPROVED VERSION
    monthly_top_products = {}
    sales_trend_months = []
    
    current_month = None
    for row in monthly_data:
        month = row[0]
        if month != current_month:
            current_month = month
            sales_trend_months.append(month)
            monthly_top_products[month] = []
        
        if len(monthly_top_products[month]) < 3:  # Only keep top 3 products per month
            monthly_top_products[month].append({
                'name': row[1],
                'sales': row[2]
            })
    
    # Pad months with fewer than 3 products with empty entries
    for month in monthly_top_products:
        while len(monthly_top_products[month]) < 3:
            monthly_top_products[month].append({
                'name': 'No product',
                'sales': 0
            })
    
    # Prepare datasets for the chart - NOW SAFE
    monthly_first_place = []
    monthly_second_place = []
    monthly_third_place = []
    
    for month in sales_trend_months:
        products = monthly_top_products.get(month, [])
        monthly_first_place.append(products[0]['sales'])
        monthly_second_place.append(products[1]['sales'])
        monthly_third_place.append(products[2]['sales'])

    # Prepare revenue vs sales data
    revenue_sales_data = []
    for product in top_products:
        revenue_sales_data.append({
            'x': product['sales'],
            'y': product['revenue'],
            'name': product['name'],
            'price': product['price']
        })

    con.close()
    
    return render_template(
        "products.html",
        top_products=top_products,
        sales_trend_months=sales_trend_months,
        sales_trend_values=[s['sales'] for s in sales_trend],
        price_range_labels=[p['range'] for p in sales_by_price],
        price_range_sales=[p['sales'] for p in sales_by_price],
        monthly_first_place=monthly_first_place,
        monthly_second_place=monthly_second_place,
        monthly_third_place=monthly_third_place,
        monthly_top_products=monthly_top_products,
        revenue_sales_data=revenue_sales_data
    )



@app.route("/map")
def mapDisplay():
    return render_template("map.html")



@app.route("/ecommercePurchases", methods=['GET','POST'])
def ecommercePurchases():
    if request.method == 'POST':
        # connect to database
        con = sqlite3.connect("database.db")

        # cursor
        cur = con.cursor()

        # get chosen days
        selected_days = request.form.get('days')

        days = []

        dates = []

        row_length = 0

        today = date.today()

        last_day = ""

        if (selected_days == "week"):
            
            # get last 7 days
            days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(6, -1, -1)]

            # get last 7 dates
            dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]

            row_length = 7

            last_day = date.today() - timedelta(days=6)

        if (selected_days == "month"):
            # get last 30 days
            days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(29, -1, -1)]

            # get last 30 dates
            dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(29, -1, -1)]

            row_length = 30

            last_day = date.today() - timedelta(days=29)       

        # get selected filter
        selected_filter = request.form.get('filters')

        data = []

        # revenue
        if(selected_filter == "revenue"):
            # get top products with the most revenue
            cur.execute('SELECT p.name AS product_name, COUNT(DISTINCT pv.id) AS view_count, COUNT(DISTINCT CASE WHEN ca.action = "add" THEN ca.id END) AS add_to_cart_count, COALESCE(pu.purchase_count, 0) AS purchase_count, COALESCE(pu.total_revenue, 0) AS total_revenue FROM products p LEFT JOIN product_views pv ON p.id = pv.product_id LEFT JOIN cart_actions ca ON p.id = ca.product_id LEFT JOIN (SELECT product_id, COUNT(id) AS purchase_count, SUM(total_price) AS total_revenue FROM purchases GROUP BY product_id) pu ON p.id = pu.product_id GROUP BY p.id ORDER BY total_revenue DESC LIMIT 10')

            data = cur.fetchall()

            # get total_price and purchase_date of all items
            cur.execute('SELECT name, total_price, purchase_date FROM purchases JOIN products ON purchases.product_id = products.id')

            purchases = cur.fetchall()

            # get selected products
            products = request.form.getlist('products')

            # turn dictionary into dataframe
            purchases_dict = pd.DataFrame.from_dict(purchases)

            default = []

            # if user has selected products
            if (products):
                # assign revenue
                default = numpy.zeros((len(products),row_length))

                for i in range(len(products)):
                    for j in range(len(dates)):
                        for k in range(len(purchases_dict)):
                            if (purchases_dict[0][k] == products[i] and purchases_dict[2][k] == dates[j]):
                                default[i][j] += purchases_dict[1][k]

                # Convert the array to list
                default = default.tolist()
            else:
                default = []

            filter_header = "Item revenue"


        # purchase
        if(selected_filter == "purchased"):
            # get top products with the most purchases
            cur.execute('SELECT p.name AS product_name, COUNT(DISTINCT pv.id) AS view_count, COUNT(DISTINCT CASE WHEN ca.action = "add" THEN ca.id END) AS add_to_cart_count, COALESCE(pu.purchase_count, 0) AS purchase_count, COALESCE(pu.total_revenue, 0) AS total_revenue FROM products p LEFT JOIN product_views pv ON p.id = pv.product_id LEFT JOIN cart_actions ca ON p.id = ca.product_id LEFT JOIN (SELECT product_id, COUNT(id) AS purchase_count, SUM(total_price) AS total_revenue FROM purchases GROUP BY product_id) pu ON p.id = pu.product_id GROUP BY p.id ORDER BY purchase_count DESC LIMIT 10')

            data = cur.fetchall()

            # get total_price and purchase_date of all items
            cur.execute('SELECT name, total_price, purchase_date FROM purchases JOIN products ON purchases.product_id = products.id')

            purchases = cur.fetchall()

            # get selected products
            products = request.form.getlist('products')

            # turn dictionary into dataframe
            purchases_dict = pd.DataFrame.from_dict(purchases)

            default = []

            # if user has selected products
            if (products):
                
                # assign revenue
                default = numpy.zeros((len(products),row_length))

                for i in range(len(products)):
                    for j in range(len(dates)):
                        for k in range(len(purchases_dict)):
                            if (purchases_dict[0][k] == products[i] and purchases_dict[2][k] == dates[j]):
                                default[i][j] += 1

                # Convert the array to list
                default = default.tolist()

            filter_header = "Items purchased"

        # cart
        if(selected_filter == "cart"):
            # order rows by cart
            cur.execute('SELECT p.name AS product_name, COUNT(DISTINCT pv.id) AS view_count, COUNT(DISTINCT CASE WHEN ca.action = "add" THEN ca.id END) AS add_to_cart_count, COALESCE(pu.purchase_count, 0) AS purchase_count, COALESCE(pu.total_revenue, 0) AS total_revenue FROM products p LEFT JOIN product_views pv ON p.id = pv.product_id LEFT JOIN cart_actions ca ON p.id = ca.product_id LEFT JOIN (SELECT product_id, COUNT(id) AS purchase_count, SUM(total_price) AS total_revenue FROM purchases GROUP BY product_id) pu ON p.id = pu.product_id GROUP BY p.id ORDER BY add_to_cart_count DESC LIMIT 10')

            data = cur.fetchall()

            # get cart rows
            cur.execute('SELECT name, action_date FROM cart_actions JOIN products ON cart_actions.product_id = products.id WHERE action = "add"')

            cart = cur.fetchall()

            # get selected products
            products = request.form.getlist('products')

            # turn dictionary into dataframe
            cart_dict = pd.DataFrame.from_dict(cart)

            default = []

            # if user has selected products
            if (products):
                
                # assign revenue
                default = numpy.zeros((len(products),row_length))

                for i in range(len(products)):
                    for j in range(len(dates)):
                        for k in range(len(cart_dict)):
                            if (cart_dict[0][k] == products[i] and cart_dict[1][k] == dates[j]):
                                default[i][j] += 1

                # Convert the array to list
                default = default.tolist()

            filter_header = "Items added to cart"

        # views
        if(selected_filter == "views"):
            # order rows by cart
            cur.execute('SELECT p.name AS product_name, COUNT(DISTINCT pv.id) AS view_count, COUNT(DISTINCT CASE WHEN ca.action = "add" THEN ca.id END) AS add_to_cart_count, COALESCE(pu.purchase_count, 0) AS purchase_count, COALESCE(pu.total_revenue, 0) AS total_revenue FROM products p LEFT JOIN product_views pv ON p.id = pv.product_id LEFT JOIN cart_actions ca ON p.id = ca.product_id LEFT JOIN (SELECT product_id, COUNT(id) AS purchase_count, SUM(total_price) AS total_revenue FROM purchases GROUP BY product_id) pu ON p.id = pu.product_id GROUP BY p.id ORDER BY view_count DESC LIMIT 10')

            data = cur.fetchall()

            # get views rows
            cur.execute('SELECT name, view_date FROM product_views JOIN products ON product_views.product_id = products.id')

            views = cur.fetchall()

            # get selected products
            products = request.form.getlist('products')

            # turn dictionary into dataframe
            views_dict = pd.DataFrame.from_dict(views)

            default = []

            # if user has selected products
            if (products):
                
                # assign revenue
                default = numpy.zeros((len(products),row_length))

                for i in range(len(products)):
                    for j in range(len(dates)):
                        for k in range(len(views_dict)):
                            if (views_dict[0][k] == products[i] and views_dict[1][k] == dates[j]):
                                default[i][j] += 1

                # Convert the array to list
                default = default.tolist()

            filter_header = "Items viewed"

        # close database
        con.commit()

        con.close()

        return render_template("ecommercePurchases.html", data=data, days=days, default=default, products=products, filter_header=filter_header, today=today, last_day=last_day)
    
    if request.method == 'GET':
        # connect to database
        con = sqlite3.connect("database.db")

        # cursor
        cur = con.cursor()

        # get last 7 days
        days = [(datetime.now() - timedelta(days=i)).strftime('%d') for i in range(6, -1, -1)]

        # get last 7 dates
        dates = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]

        # get today
        today = date.today()

        # date seven days ago
        last_day = date.today() - timedelta(days=7)

        # get selected filter
        selected_filter = request.form.get('filters')

        data = []

        # order rows by cart
        cur.execute('SELECT p.name AS product_name, COUNT(DISTINCT pv.id) AS view_count, COUNT(DISTINCT CASE WHEN ca.action = "add" THEN ca.id END) AS add_to_cart_count, COALESCE(pu.purchase_count, 0) AS purchase_count, COALESCE(pu.total_revenue, 0) AS total_revenue FROM products p LEFT JOIN product_views pv ON p.id = pv.product_id LEFT JOIN cart_actions ca ON p.id = ca.product_id LEFT JOIN (SELECT product_id, COUNT(id) AS purchase_count, SUM(total_price) AS total_revenue FROM purchases GROUP BY product_id) pu ON p.id = pu.product_id GROUP BY p.id ORDER BY view_count DESC LIMIT 10')

        data = cur.fetchall()

        # get views rows
        cur.execute('SELECT name, view_date FROM product_views JOIN products ON product_views.product_id = products.id')

        views = cur.fetchall()

        # get selected products
        products = request.form.getlist('products')

        # turn dictionary into dataframe
        views_dict = pd.DataFrame.from_dict(views)

        default = []

        # if user has selected products
        if (products):
            
            # assign revenue
            default = numpy.zeros((len(products),7))

            for i in range(len(products)):
                for j in range(len(dates)):
                    for k in range(len(views_dict)):
                        if (views_dict[0][k] == products[i] and views_dict[1][k] == dates[j]):
                            default[i][j] += 1

            # Convert the array to list
            default = default.tolist()

        filter_header = "Items viewed"

        # close database
        con.commit()

        con.close()

        return render_template("ecommercePurchases.html", data=data, days=days, default=default, filter_header=filter_header, today=today, last_day=last_day)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)