import numpy as np
import pytest
import simulation


# Test 1: Correct array dimensions
def test_array_dimensions():
    x, y, b = simulation.calculate_frame(0)

    assert x.shape == (simulation.N_POINTS,)
    assert y.shape == (simulation.N_POINTS,)


# Test 2: Correct parameter values
def test_parameter_values():
    _, _, b_first = simulation.calculate_frame(0)
    _, _, b_last = simulation.calculate_frame(
        simulation.N_FRAMES - 1
    )

    assert b_first == pytest.approx(simulation.B_MIN)
    assert b_last == pytest.approx(simulation.B_MAX)


# Test 3: Mathematical accuracy
def test_initial_curve():
    x, y, b = simulation.calculate_frame(0)

    t = np.linspace(
        0, simulation.T_MAX, simulation.N_POINTS
    )

    np.testing.assert_allclose(
        x, 2 * np.cos(t), atol=1e-12
    )

    np.testing.assert_allclose(
        y, 2 * np.sin(t), atol=1e-12
    )


# Test 4: Coordinate bounds
def test_coordinate_bounds():
    for frame in [0, simulation.N_FRAMES // 2,
                  simulation.N_FRAMES - 1]:

        x, y, b = simulation.calculate_frame(frame)

        assert np.all(np.abs(x) <= 2 + 1e-12)
        assert np.all(np.abs(y) <= 2 + 1e-12)


# Test 5: Arc length of a straight line
def test_straight_line_length():
    x = np.array([0, 3])
    y = np.array([0, 4])

    length = simulation.calculate_arc_length(x, y)

    assert length == pytest.approx(5.0)


# Test 6: Arc length of a stationary point
def test_zero_arc_length():
    x = np.array([1, 1, 1])
    y = np.array([2, 2, 2])

    length = simulation.calculate_arc_length(x, y)

    assert length == pytest.approx(0.0)


# Test 7: Analytical circle arc length
def test_circle_arc_length(monkeypatch):
    monkeypatch.setattr(simulation, "N_POINTS", 1000)

    x, y, b = simulation.calculate_frame(0)

    length = simulation.calculate_arc_length(x, y)

    assert length == pytest.approx(4 * np.pi, rel=1e-5)
