import heapq

STATION_TIME = 2
TRANSFER_TIME = 5


def split_names(text):
    return [name.strip() for name in text.split(",")]


L3 = split_names("Adly Mansour, El Haykestep, Omar Ibn El Khattab, Qubaa, Hesham Barakat, El Nozha, Nadi El Shams, Alf Maskan, Heliopolis, Haroun, Al Ahram, Koleyet El Banat, Stadium, Fair Zone, Abbassia, Abdou Pasha, El Geish, Bab El Shaaria, Attaba, Nasser, Maspero, Safaa Hegazy, Kit Kat")

LINES = {
    "1": split_names("Helwan, Ain Helwan, Helwan University, Wadi Hof, Hadayek Helwan, El Maasara, Tora El Asmant, Kozzika, Tora El Balad, Thakanat El Maadi, Maadi, Hadayek El Maadi, Dar El Salam, El Zahraa, Mar Girgis, El Malek El Saleh, Sayeda Zeinab, Saad Zaghloul, Sadat, Nasser, Orabi, Al Shohadaa, Ghamra, El Demerdash, Manshiet El Sadr, Kobri El Qobba, Hammamat El Qobba, Saray El Qobba, Hadayek El Zaitoun, Helmeyet El Zaitoun, El Matareyya, Ain Shams, Ezbet El Nakhl, El Marg, New El Marg"),
    "2": split_names("Shubra El Kheima, Koliet El Zeraa, Mezallat, Khalafawy, St Teresa, Rod El Farag, Massara, Al Shohadaa, Attaba, Mohamed Naguib, Sadat, Opera, Dokki, El Bohooth, Cairo University, Faisal, Giza, Omm El Misryeen, Sakiat Mekki, El Mounib"),
    "3A": L3 + split_names("Sudan, Imbaba, El Bohy, El Qawmia, Ring Road, Rod El Farag Axis"),
    "3B": L3 + split_names("Tawfikia, Wadi El Nil, Gamat El Dowal, Boulak El Dakrour, Cairo University"),
}

STATIONS = {st.lower(): st for line in LINES.values() for st in line}


def build_graph():
    graph = {}
    station_lines = {}

    for line, stations in LINES.items():
        for station in stations:
            station_lines.setdefault(station, []).append(line)

        for a, b in zip(stations, stations[1:]):
            graph.setdefault((a, line), []).append((b, line))
            graph.setdefault((b, line), []).append((a, line))

    for station, line in graph:
        graph[(station, line)] += [
            (station, other)
            for other in station_lines[station]
            if other != line
        ]

    return graph, station_lines


GRAPH, STATION_LINES = build_graph()


def get_station(name):
    key = " ".join(name.split()).lower()
    if key not in STATIONS:
        raise ValueError(f"محطة غير موجودة: {name}")
    return STATIONS[key]


def find_route(start, end, mode="time"):
    start, end = get_station(start), get_station(end)
    mode = mode.strip().lower()
    if mode not in ("time", "stations"):
        raise ValueError("الاختيار لازم يكون time أو stations")

    queue = [((0, 0), 0, 0, [(start, line)]) for line in STATION_LINES[start]]
    heapq.heapify(queue)
    visited = set()

    while queue:
        _, minutes, stops, path = heapq.heappop(queue)
        node = path[-1]

        if node[0] == end:
            return {"minutes": minutes, "stations": stops, "path": path}

        if node in visited:
            continue
        visited.add(node)

        for nxt in GRAPH[node]:
            transfer = nxt[0] == node[0]
            m = minutes + (TRANSFER_TIME if transfer else STATION_TIME)
            n = stops + (0 if transfer else 1)
            key = (m, n) if mode == "time" else (n, m)
            heapq.heappush(queue, (key, m, n, path + [nxt]))


def print_route(result):
    previous = None

    for station, line in result["path"]:
        if station == previous:
            print(f"  ** بدّل للخط {line} **")
        else:
            print(f"{station}  (خط {line})")
        previous = station

    print(f"\nعدد المحطات: {result['stations']} | الوقت التقريبي: {result['minutes']} دقيقة")


if __name__ == "__main__":
    start = input("From: ")
    end = input("To: ")
    mode = input("Mode (time/stations): ").strip() or "time"

    try:
        print_route(find_route(start, end, mode))
    except ValueError as e:
        print(e)
