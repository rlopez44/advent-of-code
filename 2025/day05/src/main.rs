use aoc_util;
use std::cmp::max;

fn get_id_ranges(input: &mut impl Iterator<Item = String>) -> Vec<(u64, u64)> {
    let mut fresh_items = Vec::new();
    while let Some(line) = input.next()
        && line != ""
    {
        match line
            .split('-')
            .map(|c| match c.parse() {
                Ok(n) => n,
                Err(err) => {
                    eprintln!("Error parsing fresh ID ranges: {}", err);
                    std::process::exit(1);
                }
            })
            .collect::<Vec<u64>>()[..]
        {
            [start, stop] => {
                fresh_items.push((start, stop));
            }
            _ => {
                eprintln!("ID range specified incorrectly: {}", line);
                std::process::exit(1);
            }
        }
    }

    fresh_items
}

fn merge_ranges(ranges: &mut [(u64, u64)]) -> Vec<(u64, u64)> {
    ranges.sort();
    let mut reduced_ranges = Vec::new();

    let mut curr = ranges[0];
    let mut i: usize = 1;
    while i < ranges.len() {
        let other = ranges[i];

        if curr.1 < other.0 {
            // no overlap
            reduced_ranges.push(curr);
            curr = other;
        } else if curr.0 <= other.0 && other.0 <= curr.1 {
            // overlap, partial or full
            curr = (curr.0, max(curr.1, other.1));

            // don't push because it could overlap with next range
            // unless this is the last range in the list
            if i == ranges.len() - 1 {
                reduced_ranges.push(curr);
            }
        }

        i += 1;
    }

    reduced_ranges
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";

    let mut input = aoc_util::input_to_iter(input_file);

    let mut fresh_items = get_id_ranges(&mut input);

    let items: Vec<_> = input
        .map(|line| match line.parse::<u64>() {
            Ok(n) => n,
            Err(err) => {
                eprintln!("Error parsing ingredient ID: {}", err);
                std::process::exit(1);
            }
        })
        .collect();

    // part 1
    let mut num_fresh = 0;
    for item in &items {
        for range in &fresh_items {
            let (start, stop) = range;
            if start <= item && item <= stop {
                num_fresh += 1;
                break;
            }
        }
    }
    println!("{:?}", num_fresh);

    let n_fresh_ids: u64 = merge_ranges(&mut fresh_items)
        .into_iter()
        .map(|range| range.1 - range.0 + 1)
        .sum();
    println!("{:?}", n_fresh_ids);
}
