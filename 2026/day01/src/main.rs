use aoc_util;
use std::collections::HashMap;

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";

    let input = aoc_util::input_to_iter(&input_file).map(|s| match s.parse::<u64>() {
        Ok(n) => n,
        Err(err) => {
            eprintln!("Error trying to parse id '{}': {}", s, err);
            std::process::exit(1);
        }
    });

    let mut lookup: HashMap<u64, u64> = HashMap::new();

    for id in input {
        *lookup.entry(id).or_insert(0) += 1;
    }

    let mut result: Vec<_> = lookup.keys().copied().collect::<Vec<_>>();

    result.sort_by(|a, b| {
        let v1 = lookup.get(a).unwrap();
        let v2 = lookup.get(b).unwrap();

        v1.cmp(v2)
    });

    // part 1 solution
    println!("{:?}", result.iter().rev().take(3).product::<u64>());

    // part 2 solution
    println!("{:?}", result.iter().take(3).product::<u64>());
}
