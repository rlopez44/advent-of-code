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

fn main() {
    let input_file = "./input_actual.txt";
    let lines = aoc_util::input_to_iter(input_file);
    let rotations: Vec<_> = lines.map(|s| Rotation::from_spec(&s)).collect();

    let mut pos: i32 = 50;
    let mut zeroes: i32 = 0;
    for rot in rotations.iter() {
        let mut shift = rot.clicks as i32;
        if !rot.positive {
            shift *= -1;
        }

        // we need modulo, not remainder (only really a problem for negative numbers)
        pos = (((pos + shift) % NUM_CLICKS) + NUM_CLICKS) % NUM_CLICKS;

        if pos == 0 {
            zeroes += 1;
        }
    }

    println!("{}", zeroes);
}
