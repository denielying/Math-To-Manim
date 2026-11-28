"""Pythagorean Theorem: Proof by Similar Triangles.

Render:
    .venv/bin/manim -ql examples/mathematics/pythagorean_similar_triangles.py PythagoreanSimilarTriangles
"""

from manim import *
import numpy as np


class SlowScene(Scene):
    TIME_SCALE = 1.2

    def play(self, *args, **kwargs):
        kwargs["run_time"] = kwargs.get("run_time", 1.0) * self.TIME_SCALE
        return super().play(*args, **kwargs)

    def wait(self, duration: float = 1.0, *args, **kwargs):
        return super().wait(duration * self.TIME_SCALE, *args, **kwargs)


class PythagoreanSimilarTriangles(SlowScene):
    def construct(self):
        # Title
        title = Text("Pythagorean Theorem", font_size=40, weight=BOLD, color=WHITE)
        subtitle = Text("Proof by Similar Triangles", font_size=24, color=GREY_B)
        VGroup(title, subtitle).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.4)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.1), run_time=1.0)

        # Right triangle ABC with right angle at C, hypotenuse AB horizontal
        A = np.array([-3.0, -1.0, 0.0])
        B = np.array([3.0, -1.0, 0.0])
        x_c = -1.2
        y_c = -1.0 + np.sqrt(3.0**2 - x_c**2)
        C = np.array([x_c, y_c, 0.0])
        D = np.array([x_c, -1.0, 0.0])

        tri_abc = Polygon(A, B, C, color=WHITE, stroke_width=4, fill_color=BLUE_E, fill_opacity=0.15)
        lbl_A = MathTex("A", color=WHITE).next_to(A, DOWN + LEFT, buff=0.12)
        lbl_B = MathTex("B", color=WHITE).next_to(B, DOWN + RIGHT, buff=0.12)
        lbl_C = MathTex("C", color=WHITE).next_to(C, UP, buff=0.14)

        right_C = RightAngle(Line(C, A), Line(C, B), length=0.28, color=YELLOW)

        lbl_b = MathTex("b", color=BLUE_C).next_to((A + C) / 2, UP + LEFT, buff=0.14)
        lbl_a = MathTex("a", color=GOLD).next_to((B + C) / 2, UP + RIGHT, buff=0.14)
        lbl_c = MathTex("c", color=GREEN_C).next_to((A + B) / 2, DOWN, buff=0.18)

        self.play(Create(tri_abc), FadeIn(lbl_A, lbl_B, lbl_C), Create(right_C), run_time=1.2)
        self.play(Write(lbl_a), Write(lbl_b), Write(lbl_c), run_time=0.9)
        self.wait(0.5)

        # Drop altitude CD perpendicular to AB
        step1 = Text("Drop altitude CD perpendicular to hypotenuse AB.", font_size=24, color=GREY_A)
        step1.to_edge(DOWN, buff=1.0)
        alt_CD = DashedLine(C, D, color=RED_C, stroke_width=3.5)
        dot_D = Dot(D, color=RED_C)
        lbl_D = MathTex("D", color=RED_C).next_to(D, DOWN, buff=0.14)
        right_D = RightAngle(Line(D, C), Line(D, B), length=0.24, color=RED_C)

        self.play(Write(step1), Create(alt_CD), FadeIn(dot_D, lbl_D), Create(right_D), run_time=1.0)
        self.wait(0.5)

        # First similarity: △ACD ~ △ABC
        tri_acd = Polygon(A, C, D, color=BLUE_C, stroke_width=4, fill_color=BLUE_C, fill_opacity=0.25)
        step2 = MathTex(
            r"\triangle ACD \sim \triangle ABC \text{ (AA: } \angle A \text{ shared, } 90^\circ \text{)}",
            font_size=26,
            color=BLUE_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(step1, step2), FadeIn(tri_acd), run_time=0.9)
        self.wait(0.5)

        ratio1 = MathTex(
            r"\frac{AD}{AC} = \frac{AC}{AB}",
            font_size=28,
            color=BLUE_C,
        ).to_edge(DOWN, buff=1.0)
        hl_AD = Line(A, D, color=YELLOW, stroke_width=6)
        hl_AC = Line(A, C, color=YELLOW, stroke_width=6)
        hl_AB1 = Line(A, B, color=GREEN_C, stroke_width=6)
        self.play(
            ReplacementTransform(step2, ratio1),
            Create(hl_AD), Create(hl_AC), Create(hl_AB1),
            run_time=0.9,
        )
        self.wait(0.8)

        sub1 = MathTex(
            r"\frac{AD}{b} = \frac{b}{c}",
            font_size=28,
            color=BLUE_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(
            ReplacementTransform(ratio1, sub1),
            FadeOut(hl_AD, hl_AC, hl_AB1),
            run_time=0.8,
        )
        self.wait(0.7)

        eq1 = MathTex(
            r"b^2 = c \cdot AD",
            font_size=30,
            color=BLUE_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(sub1, eq1), run_time=0.8)
        self.wait(0.8)
        # Keep b^2 formula on the right side of the screen
        self.play(eq1.animate.scale(0.85).to_corner(UR, buff=0.6).shift(DOWN * 0.9), run_time=0.7)

        # Second similarity: △CBD ~ △ABC
        tri_cbd = Polygon(C, B, D, color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.25)
        step3 = MathTex(
            r"\triangle CBD \sim \triangle ABC \text{ (AA: } \angle B \text{ shared, } 90^\circ \text{)}",
            font_size=26,
            color=GOLD,
        ).to_edge(DOWN, buff=1.0)
        self.play(FadeOut(tri_acd), FadeIn(tri_cbd), Write(step3), run_time=0.9)
        self.wait(0.5)

        ratio2 = MathTex(
            r"\frac{BD}{BC} = \frac{BC}{AB}",
            font_size=28,
            color=GOLD,
        ).to_edge(DOWN, buff=1.0)
        hl_BD = Line(B, D, color=YELLOW, stroke_width=6)
        hl_BC = Line(B, C, color=YELLOW, stroke_width=6)
        hl_AB2 = Line(A, B, color=GREEN_C, stroke_width=6)
        self.play(
            ReplacementTransform(step3, ratio2),
            Create(hl_BD), Create(hl_BC), Create(hl_AB2),
            run_time=0.9,
        )
        self.wait(0.8)

        sub2 = MathTex(
            r"\frac{BD}{a} = \frac{a}{c}",
            font_size=28,
            color=GOLD,
        ).to_edge(DOWN, buff=1.0)
        self.play(
            ReplacementTransform(ratio2, sub2),
            FadeOut(hl_BD, hl_BC, hl_AB2),
            run_time=0.8,
        )
        self.wait(0.7)

        eq2 = MathTex(
            r"a^2 = c \cdot BD",
            font_size=30,
            color=GOLD,
        ).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(sub2, eq2), run_time=0.8)
        self.wait(0.8)
        # Keep a^2 formula below b^2 formula
        self.play(eq2.animate.scale(0.85).next_to(eq1, DOWN, buff=0.35, aligned_edge=LEFT), run_time=0.7)

        # Combine both equations
        step4 = MathTex(
            r"b^2 + a^2 = c \cdot AD + c \cdot BD = c(AD + BD)",
            font_size=28,
            color=WHITE,
        ).to_edge(DOWN, buff=1.0)
        self.play(FadeOut(tri_cbd), Write(step4), run_time=0.9)
        self.wait(0.6)

        # Final conclusion: AD + BD = c -> b^2 + a^2 = c^2
        conclusion = MathTex(
            r"b^2 + a^2 = c^2 \quad \blacksquare",
            font_size=36,
            color=GREEN_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(
            ReplacementTransform(step4, conclusion),
            tri_abc.animate.set_stroke(GREEN_C, width=5),
            run_time=1.0,
        )
        self.wait(1.5)
