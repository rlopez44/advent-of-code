use aoc_util;
use std::fmt;

const NUM_CLICKS: i32 = 100;

struct Rotation {
    positive: bool,
    clicks: u32,
}

impl Rotation {
    fn from_spec(spec: &str) -> Self {
        let mut chars = spec.chars();
        let positive = if let Some(val) = chars.next() {
            val == 'R'
        } else {
            eprintln!("Incorrect spec: {}", spec);
            std::process::exit(1);
        };

        let clicks: u32 = match chars.collect::<String>().parse() {
            Ok(n) => n,
            Err(err) => {
                eprintln!("{}", err);
                std::process::exit(1);
            }
        };

        Rotation {
            positive: positive,
            clicks: clicks,
        }
    }
}

impl fmt::Display for Rotation {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(
            f,
            "Rotation {{ positive: {}, clicks: {} }}",
            self.positive, self.clicks
        )
    }
}

fn modulo(num: i32, mod_: i32) -> i32 {
    // we need modulo, not remainder (only really a problem for negative numbers)
    ((num % mod_) + mod_) % mod_
}

fn count_zeroes<'a>(rotations: impl Iterator<Item = &'a Rotation>, all_zeroes: bool) -> u32 {
    let mut zeroes: u32 = 0;

    let mut pos: i32 = 50;
    for rot in rotations {
        let mut shift = rot.clicks as i32;

        if all_zeroes {
            let click: i32 = if !rot.positive { -1 } else { 1 };
            for _ in 1..=shift {
                pos = modulo(pos + click, NUM_CLICKS);
                if pos == 0 {
                    zeroes += 1;
                }
            }
        } else {
            if !rot.positive {
                shift *= -1;
            }

            pos = modulo(pos + shift, NUM_CLICKS);

            if pos == 0 {
                zeroes += 1;
            }
        }
    }

    zeroes
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";
    let lines = aoc_util::input_to_iter(input_file);
    let rotations: Vec<_> = lines.map(|s| Rotation::from_spec(&s)).collect();

    // part 1
    println!("{}", count_zeroes(rotations.iter(), false));

    // part 2
    println!("{}", count_zeroes(rotations.iter(), true));
}
