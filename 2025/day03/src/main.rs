use aoc_util;

fn get_max_joltage(bank: &[u8]) -> u32 {
    let mut result = 0;
    for (idx, left) in bank.iter().enumerate() {
        for right in &bank[idx + 1..] {
            let n: u32 = match str::from_utf8(&[*left, *right]) {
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
            };

            if n > result {
                result = n
            }
        }
    }
    result
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";
    let banks = aoc_util::input_to_iter(input_file);
    let result: u32 = banks.map(|bank| get_max_joltage(bank.as_bytes())).sum();

    // part 1
    println!("{}", result);
}
