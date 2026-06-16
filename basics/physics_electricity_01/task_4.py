from manim import Scene, WHITE, Rectangle, UP, LEFT, RIGHT, GREEN, RED, VGroup, DOWN, Text, Axes, BLUE, ValueTracker, always_redraw, linear, Dot
import numpy as np


def Battery(level: float):
    body = Rectangle(height=1, width=2, color=WHITE)
    tip = Rectangle(height=0.4, width=0.2, color=WHITE).next_to(body, RIGHT, buff=0)
    
    charge = Rectangle(
        height=0.8, 
        width=1.8 * level, 
        fill_opacity=1, 
        color=GREEN if level > 0.2 else RED
    ).align_to(body, LEFT).shift(RIGHT * 0.1)
    
    battery = VGroup(body, tip, charge)

    percentage = Text(f"{int(level * 100)}%").next_to(battery, DOWN, buff=0.1)
    return VGroup(battery, percentage)


class Acumulator(Scene):
    def construct(self):
        time_tracker = ValueTracker(0.0)
        
        def get_battery_level():
            t = time_tracker.get_value()
            v = 5 - 0.15 * t

            level = (v - 2) / (5 - 2) 
            return np.clip(level, 0, 1)


        battery = always_redraw(lambda: Battery(get_battery_level()).to_edge(UP + RIGHT))

        axes = Axes(x_range=(0, 20), y_range=(0, 6), axis_config={"include_numbers": True})
        
        dot = always_redraw(lambda: Dot(
            point=axes.c2p(time_tracker.get_value(), 5 - 0.15 * time_tracker.get_value()),
            color=RED
        ))

        labels = axes.get_axis_labels(x_label="Time [s]", y_label="Voltage [V]")
        chart = axes.plot(lambda t: 5 - 0.15 * t, color=BLUE)

        graph = VGroup(axes, labels, chart, dot)
        self.add(graph, battery)
        
        self.wait(1)
        self.play(time_tracker.animate.set_value(20), run_time=5, rate_func=linear)
        self.wait()
