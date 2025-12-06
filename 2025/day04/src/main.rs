use aoc_util;

fn count_accessible_rolls(diagram: &[Vec<char>]) -> u32 {
    let mut total = 0;
    for (i, row) in diagram.iter().enumerate() {
        for (j, char) in row.iter().enumerate() {
            if *char != '@' {
                continue;
            }

            'neighbor_check: {
                let mut neighbors = 0;
                let krange = if i == 0 {
                    0..=1
                } else if i == diagram.len() - 1 {
                    i - 1..=diagram.len() - 1
                } else {
                    i - 1..=i + 1
                };

                for k in krange {
                    let lrange = if j == 0 {
                        0..=1
                    } else if j == row.len() - 1 {
                        j - 1..=row.len() - 1
                    } else {
                        j - 1..=j + 1
                    };

                    for l in lrange {
                        if (k != i || l != j) && diagram[k][l] == '@' {
                            neighbors += 1;
                        }

                        if neighbors >= 4 {
                            break 'neighbor_check;
                        }
                    }
                }

                total += 1;
            }
        }
    }

    total
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";

    let input: Vec<Vec<char>> = aoc_util::input_to_iter(input_file)
        .map(|l| l.chars().collect())
        .collect();

    // part 1
    let result = count_accessible_rolls(&input);
    println!("{}", result);
}
