use aoc_util;

fn parse_problems(input: &[String], cephalopod: bool) -> Vec<Vec<u64>> {
    // Transpose input and group problems together.
    // We take advantage of the fact that problems
    // are separated by a full column of whitespace.
    let problems_transposed: Vec<Vec<u64>>;

    if cephalopod {
        let problems: Vec<Vec<char>> = input
            .into_iter()
            .map(|line| line.chars().collect())
            .collect();

        let rows = problems.len();
        let cols = problems[0].len();
        problems_transposed = (0..cols)
            .map(|j| (0..rows).map(|i| problems[i][j]).collect())
            .map(|s: String| s.trim().to_string())
            .fold(vec![vec![]], |mut acc, s| {
                // empty strings separate the problems
                if s == "" {
                    acc.push(Vec::new());
                } else {
                    acc.last_mut().unwrap().push(match s.parse() {
                        Ok(n) => n,
                        Err(err) => {
                            eprintln!("Couldn't convert operand '{}' to int: {}", s, err);
                            std::process::exit(1);
                        }
                    });
                }

                acc
            });
    } else {
        let problems: Vec<Vec<String>> = input
            .into_iter()
            .map(|line| {
                line.trim()
                    .split_ascii_whitespace()
                    .map(|s| s.to_string())
                    .collect()
            })
            .collect();

        // transpose the problems to make calculation easy
        let rows = problems.len();
        let cols = problems[0].len();
        problems_transposed = (0..cols)
            .map(|j| {
                (0..rows)
                    .map(|i| match problems[i][j].parse() {
                        Ok(n) => n,
                        Err(err) => {
                            eprintln!(
                                "Couldn't convert operand '{}' to int: {}",
                                problems[i][j], err
                            );
                            std::process::exit(1);
                        }
                    })
                    .collect()
            })
            .collect();
    }

    problems_transposed
}

fn calculate_answers(input: &[String], cephalopod: bool) -> Vec<u64> {
    let mut input_rows = input.to_vec();

    let operations: Vec<String> = if let Some(row) = input_rows.pop() {
        row.trim()
            .split_whitespace()
            .map(|s| s.to_string())
            .collect()
    } else {
        eprintln!("Error: input is empty");
        std::process::exit(1);
    };

    let problems = parse_problems(&input_rows, cephalopod);

    std::iter::zip(operations, problems)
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
    let input = aoc_util::input_to_vec(input_file);

    // part 1
    let mut result: u64 = calculate_answers(&input, false).into_iter().sum();
    println!("{}", result);

    // part 2
    result = calculate_answers(&input, true).into_iter().sum();
    println!("{}", result);
}
