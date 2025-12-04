use aoc_util;

fn is_invalid_id(id: &str, part_one: bool) -> bool {
    let n_digits = id.len();

    if part_one {
        // only IDs with even # of digits could have twice-repeating sequence
        if n_digits & 1 == 1 {
            return false;
        }

        // if pattern repeats exactly twice then the two
        // halves of the ID must equal each other
        let (left, right) = id.split_at(n_digits / 2);
        left == right
    } else {
        /*
         * Paterns must start with first digit of ID, so
         * use pointer that walks the digits until we find
         * a repeat of the first digit. Let N be the number
         * of digits walked so far, not including the current
         * digit (equal to the index of the current digit).
         *
         * Check the following:
         *     1. Length of ID is divisible by N
         *     2. First N digits is repeated through end of ID
         *
         * If both conditions are true, the number is invalid.
         * Otherwise, continue walking the pointer and increasing
         * N until next repeat of first digit, then re-check
         * the two conditions. If all digits are walked by the
         * pointer before both conditions are met then the digit
         * is valid.
         */
        let mut idx: usize = 0;
        let digits = id.as_bytes();
        while idx < n_digits - 1 {
            idx += 1;

            'pattern_check: {
                if digits[idx] == digits[0] && n_digits % idx == 0 {
                    for offset in (idx..n_digits).step_by(idx) {
                        if digits[..idx] != digits[offset..offset + idx] {
                            break 'pattern_check;
                        }
                    }
                    return true;
                }
            }
        }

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
    let mut result = count_invalid_ids(&input, true);
    println!("{}", result);

    // part 2
    result = count_invalid_ids(&input, false);
    println!("{}", result);
}
