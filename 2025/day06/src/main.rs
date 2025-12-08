use aoc_util;

fn calculate_answers(input: &[Vec<String>]) -> Vec<u64> {
    let mut problems = input.to_vec();
    let operations = if let Some(row) = problems.pop() {
        row
    } else {
        eprintln!("Error: input is empty");
        std::process::exit(1);
    };

    // transpose the problems to make calculation easy
    let cols = operations.len();
    let rows = problems.len();
    let problems_transposed: Vec<Vec<u64>> = (0..cols)
        .map(|j| {
            (0..rows)
                .map(|i| match problems[i][j].parse() {
                    Ok(n) => n,
                    Err(err) => {
                        eprintln!("Couldn't convert problems to ints: {}", err);
                        std::process::exit(1);
                    }
                })
                .collect()
        })
        .collect();

    std::iter::zip(operations, problems_transposed)
        .map(|(operation, inputs)| match operation.as_str() {
            "+" => inputs.into_iter().sum(),
            "*" => inputs.into_iter().product(),
            _ => {
                eprintln!("Unexpected operation: '{}'", operation);
                std::process::exit(1);
            }
        })
        .collect()
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";
    let input: Vec<Vec<String>> = aoc_util::input_to_iter(input_file)
        .map(|line| {
            line.trim()
                .split_ascii_whitespace()
                .map(|s| s.to_string())
                .collect()
        })
        .collect();

    let result: u64 = calculate_answers(&input).into_iter().sum();
    println!("{:?}", result);
}
