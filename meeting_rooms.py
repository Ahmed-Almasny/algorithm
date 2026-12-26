import heapq


def min_meeting_rooms(intervals):
    end_times = []

    for start, end in sorted(intervals):
        if end_times and end_times[0] <= start:
            heapq.heapreplace(end_times, end)
        else:
            heapq.heappush(end_times, end)

    return len(end_times)


meetings = [[0, 30], [5, 10], [15, 20]]

print(min_meeting_rooms(meetings))
