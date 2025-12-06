use aoc_util;

/// We can use a greedy approach and take the largest
/// battery eligible for a given digit. To be eligible,
/// a battery must be to the right of all batteries
/// selected for previous digits, and must have enough
/// neighbors on its right to fill in the remaining digits.
fn get_max_joltage(bank: &[u8], size: usize) -> u64 {
    // pre-fill digits with first N=size batteries
    let mut digits: Vec<u8> = Vec::with_capacity(size);
    digits.extend_from_slice(match bank.split_at_checked(size) {
        Some((chunk, _)) => chunk,
        None => {
            eprintln!(
                "Error: Banks are smaller than batteries requested ({})",
                size
            );
            std::process::exit(1);
        }
    });

    let mut dest_idx = 0usize;
    let mut src_idx = dest_idx + 1;
    let mut sentinel: Option<usize>;

    while dest_idx < size {
        // find largest eligible battery for the digit,
        // if different than the one pre-filled in
        sentinel = None;
        for j in src_idx..=bank.len() + dest_idx - size {
            if digits[dest_idx] < bank[j] {
                digits[dest_idx] = bank[j];
                sentinel = Some(j);
            }
        }

        if let Some(j) = sentinel {
            // Battery found. Replace this and remaining digits
            // with selected battery and it's immediate neighbors
            // on the right. These will serve as the new
            // "pre-filled" values for the remaining digits.
            let dest_range = dest_idx + 1..size;
            let src_range = j + 1..j + size - dest_idx;
            digits[dest_range].copy_from_slice(&bank[src_range]);
            src_idx = j + 1;
        } else {
            // No battery found. Moving on to next digit
            // so eligible battery range moves up by 1.
            src_idx += 1;
        }

        dest_idx += 1;
    }

    match str::from_utf8(&digits) {
        Ok(val) => match val.parse() {
            Ok(num) => num,
            Err(err) => {
                eprintln!("Could not convert joltage to integer: {}", err);
                std::process::exit(1);
            }
        },
        Err(err) => {
            eprintln!("Unexpected value for joltage digits: {}", err);
            std::process::exit(1);
        }
    }
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";
    let banks = aoc_util::input_to_vec(input_file);
    let mut result: u64 = banks
        .iter()
        .map(|bank| get_max_joltage(bank.as_bytes(), 2usize))
        .sum();

    // part 1
    println!("{}", result);

    // part 2
    result = banks
        .iter()
        .map(|bank| get_max_joltage(bank.as_bytes(), 12usize))
        .sum();
    println!("{}", result);
}
