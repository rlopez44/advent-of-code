use aoc_util;

fn is_invalid_id(id: &str, part_one: bool) -> bool {
    let n_digits = id.len();

    if part_one {
        // only IDs with even # of digits could have twice-repeating sequence
        if n_digits & 1 == 1 {
            return false;
        }

        let (left, right) = id.split_at(n_digits / 2);
        left == right
    } else {
        // TODO
        false
    }
}

fn count_invalid_ids(input: &str, part_one: bool) -> u64 {
    let mut invalid_id_sum: u64 = 0;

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

            if is_invalid_id(&s, part_one) {
                invalid_id_sum += n;
            }
        }
    }

    invalid_id_sum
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
    let result = count_invalid_ids(&input, true);
    println!("{}", result);
}
