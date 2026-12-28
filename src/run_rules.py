from pathlib import Path
import clips

RULES_PATH = Path(__file__).resolve().parent.parent / "knowledge" / "rules.clp"


def run_scenario(name, facts_to_assert=None):
    print(f"\n=== Сценарій {name} ===")
    env = clips.Environment()
    env.load(str(RULES_PATH))
    env.reset()
    if facts_to_assert:
        for fact_str in facts_to_assert:
            env.assert_string(fact_str)
    env.run()


if __name__ == "__main__":
    # Базовий запуск з deffacts (T1)
    run_scenario("T1 (базовий: ясно, середа, 1500 грн)")

    # T2: сильний дощ
    run_scenario("T2 (сильний дощ)", [
        "(середовище (погода сильний-дощ) (сезон осінь) (день_тижня середа))"
    ])

    # T4: новачок з гідом на T3
    run_scenario("T4 (виняток: новачок з гідом на T3)", [
        "(турист (id Гість-З-Гідом) (бюджет 1500) (підготовка новачок) (гід так))"
    ])