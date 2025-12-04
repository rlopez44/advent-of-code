use aoc_util;

fn count_invalid_ids(input: &str) -> u64 {
    let mut invalid_ids: u64 = 0;

    for spec in input.split(',') {
        let endpoints: Vec<u64> = spec
            .split('-')
            .map(|n| match n.parse() {
                Ok(n) => n,
                Err(err) => {
                    eprintln!("Incorrect input format: {}", err);
                    std::process::exit(1);
                }
            })
            .collect();

        let (start, stop) = match &endpoints[..] {
            [start, stop] => (*start, *stop),
            _ => {
                eprintln!("Incorrect range format: {:?}", endpoints);
                std::process::exit(1);
            }
        };

        for n in start..=stop {
            let s = n.to_string();

            // only IDs with even # of digits could have twice-repeating sequence
            let n_digits = s.len();
            if n_digits & 1 == 1 {
                continue;
            }

            let (left, right) = s.split_at(n_digits / 2);
            if left == right {
                invalid_ids += n;
            }
        }
    }

    invalid_ids
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";
    let mut lines = aoc_util::input_to_iter(input_file);
    // input should be one line
    let input = if let Some(val) = lines.next() {
        val
    } else {
        eprintln!("Input file incorrectly formatted. Expected one line.");
        std::process::exit(1);
    };

    // part 1
    let result = count_invalid_ids(&input);
    println!("{}", result);
}
