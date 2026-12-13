points = {(1, 1), (5, 5), (0, 3)}

agent = (2, 2)

nearest = min(
    points,
    key=lambda point: abs(point[0] - agent[0]) +
                      abs(point[1] - agent[1])
)

print(nearest)